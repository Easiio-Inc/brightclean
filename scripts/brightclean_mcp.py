#!/usr/bin/env python3
"""Tiny newline-delimited JSON-RPC stdio adapter (no MCP package required)."""
import argparse,json,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT)); sys.path.insert(0,str(ROOT/'backend'))
from backend.ai_demo_core import WebMCPCore
from backend.crm_core import SoloCRM

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--memory',action='store_true'); ns=ap.parse_args()
    db=':memory:' if ns.memory else str(ROOT/'data/class3-demo-crm.db')
    core=WebMCPCore(SoloCRM(db))
    for line in sys.stdin:
        try:
            req=json.loads(line); method=req.get('method'); params=req.get('params') or {}
            if method=='initialize': result={'protocolVersion':'2024-11-05','capabilities':{'tools':{}},'serverInfo':{'name':'brightclean-classroom-demo','version':'1.0'}}
            elif method=='notifications/initialized': continue
            elif method=='tools/list': result={'tools':core.list_tools()}
            elif method=='tools/call':
                value=core.call(params.get('name',''),params.get('arguments') or {})
                result={'content':[{'type':'text','text':json.dumps(value,separators=(',',':'))}],'structuredContent':value,'isError':False}
            else: raise ValueError('Method not found')
            out={'jsonrpc':'2.0','id':req.get('id'),'result':result}
        except Exception as e: out={'jsonrpc':'2.0','id':req.get('id') if 'req' in locals() else None,'error':{'code':-32602,'message':str(e)}}
        print(json.dumps(out),flush=True)
if __name__=='__main__': main()
