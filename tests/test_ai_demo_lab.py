import base64
import json
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))

class FakeCRM:
    def __init__(self): self.writes=[]; self.lock=threading.Lock()
    def ensure_website(self, **kwargs): return {'id':7,'organization_id':3}
    def create_contact(self, **kwargs):
        with self.lock:
            self.writes.append(kwargs)
            return {'id':99}

class AIDemoCoreTests(unittest.TestCase):
    def test_demo_ui_hides_empty_preview_and_chatbot_overlap(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        css = (ROOT / "assets/css/styles.css").read_text(encoding="utf-8")
        js = (ROOT / "assets/js/main.js").read_text(encoding="utf-8")
        self.assertIn('id="vision-preview"', html)
        self.assertIn("[hidden]{display:none!important}", css)
        self.assertIn("ai-lab-in-view", css)
        self.assertIn("IntersectionObserver", js)
        self.assertIn("ai-lab-in-view", js)

    def setUp(self):
        from backend.ai_demo_core import WebMCPCore
        self.crm=FakeCRM(); self.core=WebMCPCore(self.crm,secret=b'x'*32,clock=lambda:1000)
        self.payload={'name':'Ada','email':'ada@example.com','zip_code':'95112','service':'deep','message':'Kitchen priority'}

    def test_only_four_fixed_tools_and_fixed_identity(self):
        self.assertEqual([x['name'] for x in self.core.list_tools()],['get_service_catalog','check_service_area','get_service_policy','create_cleaning_inquiry'])
        result=self.core.call('get_service_catalog',{})
        self.assertEqual(result['site']['site_id'],'class3-brightclean-san-jose')
        self.assertTrue(result['fictional_demo'])
        with self.assertRaises(ValueError): self.core.call('browse_crm',{})

    def test_inquiry_is_preview_then_confirmed_write(self):
        preview=self.core.call('create_cleaning_inquiry',self.payload)
        self.assertEqual(preview['status'],'confirmation_required'); self.assertEqual(self.crm.writes,[])
        confirmed=self.core.call('create_cleaning_inquiry',{**self.payload,'confirmation_token':preview['confirmation_token']})
        self.assertEqual(confirmed['status'],'created'); self.assertEqual(len(self.crm.writes),1)
        self.assertNotIn('id',confirmed); self.assertTrue(confirmed['reference'].startswith('BC-'))
        again=self.core.call('create_cleaning_inquiry',{**self.payload,'confirmation_token':preview['confirmation_token']})
        self.assertEqual(again,confirmed); self.assertEqual(len(self.crm.writes),1)

    def test_concurrent_confirmation_is_atomic_and_idempotent(self):
        preview=self.core.call('create_cleaning_inquiry',self.payload)
        confirmed={**self.payload,'confirmation_token':preview['confirmation_token']}
        barrier=threading.Barrier(8)
        results=[]
        def submit():
            barrier.wait()
            results.append(self.core.call('create_cleaning_inquiry',confirmed))
        threads=[threading.Thread(target=submit) for _ in range(8)]
        for thread in threads: thread.start()
        for thread in threads: thread.join(timeout=2)
        self.assertTrue(all(not thread.is_alive() for thread in threads))
        self.assertEqual(len(self.crm.writes),1)
        self.assertEqual(len(results),8)
        self.assertTrue(all(result==results[0] for result in results))

    def test_public_demo_transport_requires_json_origin_and_rate_limit(self):
        source=(ROOT/'public_server.py').read_text(encoding='utf-8')
        self.assertIn("'http://127.0.0.1:8188','http://localhost:8188'",source)
        self.assertIn('application/json required',source)
        self.assertIn('demo_rate_lock',source)
        self.assertIn('len(self.server.demo_image_calls)>=10',source)
        self.assertIn('len(self.server.demo_tool_calls)>=30',source)
        self.assertIn("bind_host='0.0.0.0' if public_host else '127.0.0.1'",source)

    def test_changed_expired_and_invalid_tokens_do_not_write(self):
        p=self.core.call('create_cleaning_inquiry',self.payload)
        with self.assertRaises(ValueError): self.core.call('create_cleaning_inquiry',{**self.payload,'email':'other@example.com','confirmation_token':p['confirmation_token']})
        self.core.clock=lambda:2000
        with self.assertRaises(ValueError): self.core.call('create_cleaning_inquiry',{**self.payload,'confirmation_token':p['confirmation_token']})
        with self.assertRaises(ValueError): self.core.call('create_cleaning_inquiry',{**self.payload,'confirmation_token':'bad'})
        self.assertEqual(self.crm.writes,[])

    def test_zip_policy_and_validation(self):
        self.assertTrue(self.core.call('check_service_area',{'zip_code':'95112'})['in_demo_area'])
        self.assertFalse(self.core.call('check_service_area',{'zip_code':'90210'})['in_demo_area'])
        with self.assertRaises(ValueError): self.core.call('create_cleaning_inquiry',{'name':'x'})

    def test_bounded_image_validation_and_safe_mock_result(self):
        from backend.ai_demo_core import analyze_image, ImageValidationError, MAX_IMAGE_BYTES
        png=b'\x89PNG\r\n\x1a\n'+b'x'*40
        out=analyze_image(png,'image/png',mode='mock')
        self.assertEqual(out['provider'],'deterministic-mock'); self.assertTrue(out['observations'])
        self.assertIn('limitations',out); self.assertIn('confidence',out)
        blob=json.dumps(out).lower()
        self.assertNotIn('quote',blob); self.assertNotIn('guarantee',blob); self.assertNotIn('diagnosis',blob)
        with self.assertRaises(ImageValidationError): analyze_image(b'GIF89a','image/gif',mode='mock')
        with self.assertRaises(ImageValidationError): analyze_image(png,'image/jpeg',mode='mock')
        with self.assertRaises(ImageValidationError): analyze_image(b'\xff\xd8\xff'+b'x'*MAX_IMAGE_BYTES,'image/jpeg',mode='mock')

    def test_stdio_mcp_initialize_list_and_call(self):
        requests=[
          {'jsonrpc':'2.0','id':1,'method':'initialize','params':{}},
          {'jsonrpc':'2.0','id':2,'method':'tools/list','params':{}},
          {'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'get_service_policy','arguments':{}}},
        ]
        p=subprocess.run([sys.executable,str(ROOT/'scripts/brightclean_mcp.py'),'--memory'],input=''.join(json.dumps(x)+'\n' for x in requests),text=True,capture_output=True,timeout=5)
        self.assertEqual(p.returncode,0,p.stderr)
        rows=[json.loads(x) for x in p.stdout.splitlines()]
        self.assertEqual(rows[0]['result']['serverInfo']['name'],'brightclean-classroom-demo')
        self.assertEqual(len(rows[1]['result']['tools']),4)
        self.assertIn('content',rows[2]['result'])

if __name__=='__main__': unittest.main()
