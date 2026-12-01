"""Transport-independent, bounded classroom Vision and WebMCP behavior."""
from __future__ import annotations
import base64, hashlib, hmac, json, os, re, threading, time, urllib.request
from typing import Any, Callable

SITE={'site_id':'class3-brightclean-san-jose','name':'BrightClean San Jose','location':'San Jose, California'}
MAX_IMAGE_BYTES=4*1024*1024
TOKEN_TTL_SECONDS=300
ALLOWED_MIMES={'image/jpeg':b'\xff\xd8\xff','image/png':b'\x89PNG\r\n\x1a\n','image/webp':b'RIFF'}
DEMO_ZIPS={'95110','95111','95112','95113','95116','95117','95118','95119','95120','95121','95122','95123','95124','95125','95126','95127','95128','95129','95130','95131','95132','95133','95134','95135','95136','95138','95139','95148'}

class ImageValidationError(ValueError): pass

def _validate_image(data:bytes,mime:str)->None:
    if mime not in ALLOWED_MIMES: raise ImageValidationError('Only JPEG, PNG, and WebP images are accepted')
    if not data or len(data)>MAX_IMAGE_BYTES: raise ImageValidationError(f'Image must be between 1 byte and {MAX_IMAGE_BYTES} bytes')
    magic=ALLOWED_MIMES[mime]
    valid=data.startswith(magic) and (mime!='image/webp' or len(data)>=12 and data[8:12]==b'WEBP')
    if not valid: raise ImageValidationError('File content does not match its declared image type')

def _mock_analysis(data:bytes,mime:str)->dict[str,Any]:
    choices=[
      ['A furnished indoor room is visible.','Several horizontal surfaces may be candidates for routine dusting.','The image appears suitable for discussing cleaning priorities.'],
      ['An indoor household area is visible.','Floor and reachable surfaces can be discussed as separate priorities.','Lighting and angle hide some details.'],
      ['A residential scene is visible.','The photo provides general visual context, not a complete room inspection.','Small or obscured areas cannot be assessed reliably.']]
    obs=choices[int(hashlib.sha256(data).hexdigest()[:2],16)%len(choices)]
    return {'ok':True,'provider':'deterministic-mock','mime_type':mime,'observations':obs,'confidence':'medium','limitations':['Classroom demonstration only.','A single image can miss hidden, off-camera, or poorly lit conditions.','Use observations only to discuss priorities; a person must verify the scope.'],'safety_note':'This is not a price estimate, professional assessment, or safety determination.'}

def analyze_image(data:bytes,mime:str,mode:str='auto',api_key:str|None=None,base_url:str|None=None,model:str|None=None)->dict[str,Any]:
    _validate_image(data,mime)
    key=api_key or os.environ.get('EASIIO_CHATBOT_LLM_API_KEY','')
    if mode=='mock' or not key: return _mock_analysis(data,mime)
    prompt=('Describe only visible cleaning-related observations for a classroom demo. Return JSON with observations (array of 1-5 cautious strings), confidence (low/medium/high), and limitations (array). Do not provide price, diagnosis, hazard or safety guarantees.')
    payload={'model':model or os.environ.get('EASIIO_CHATBOT_LLM_MODEL','gpt-4o-mini'),'temperature':0,'response_format':{'type':'json_object'},'messages':[{'role':'user','content':[{'type':'text','text':prompt},{'type':'image_url','image_url':{'url':f'data:{mime};base64,{base64.b64encode(data).decode()}'}}]}]}
    try:
        url=(base_url or os.environ.get('EASIIO_CHATBOT_LLM_BASE_URL','https://api.openai.com/v1')).rstrip('/')+'/chat/completions'
        req=urllib.request.Request(url,json.dumps(payload).encode(),{'Authorization':f'Bearer {key}','Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=12) as response: raw=json.loads(response.read())
        value=json.loads(raw['choices'][0]['message']['content'])
        observations=[str(x)[:300] for x in value.get('observations',[]) if str(x).strip()][:5]
        if not observations: raise ValueError('empty observations')
        return {'ok':True,'provider':'configured-vision','mime_type':mime,'observations':observations,'confidence':value.get('confidence','low') if value.get('confidence') in {'low','medium','high'} else 'low','limitations':[str(x)[:300] for x in value.get('limitations',[])][:4]+['A person must verify the scope.'],'safety_note':'This is not a price estimate, professional assessment, or safety determination.'}
    except Exception:
        result=_mock_analysis(data,mime); result['fallback_reason']='Configured vision was unavailable; deterministic classroom fallback used.'; return result

class WebMCPCore:
    def __init__(self,crm,secret:bytes|None=None,clock:Callable[[],float]=time.time):
        self.crm=crm; self.secret=secret or os.urandom(32); self.clock=clock; self.completed={}; self._confirmation_lock=threading.Lock()
    def list_tools(self):
        schemas={
          'get_service_catalog':{},'check_service_area':{'zip_code':'string'},'get_service_policy':{},
          'create_cleaning_inquiry':{'name':'string','email':'string','phone':'string?','zip_code':'string','service':'string','message':'string?','confirmation_token':'string?'}}
        return [{'name':n,'description':d,'inputSchema':{'type':'object','properties':{k:{'type':'string'} for k in schemas[n]},'additionalProperties':False}} for n,d in [
          ('get_service_catalog','Return fictional classroom service examples.'),('check_service_area','Check a ZIP against the fictional demo area.'),('get_service_policy','Return cautious demo policies.'),('create_cleaning_inquiry','Preview an inquiry, then create it only with explicit confirmation.')]]
    def _base(self): return {'site':SITE.copy(),'fictional_demo':True}
    def _inquiry(self,a):
        allowed={'name','email','phone','zip_code','service','message'}
        p={k:str(a.get(k,'')).strip()[:500] for k in allowed}
        if not p['name'] or not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',p['email']) or not re.fullmatch(r'\d{5}',p['zip_code']) or p['service'] not in {'standard','deep','recurring'}: raise ValueError('name, valid email, 5-digit ZIP, and standard/deep/recurring service are required')
        return p
    def _encoded(self,p): return json.dumps(p,sort_keys=True,separators=(',',':')).encode()
    def _token(self,p):
        body=base64.urlsafe_b64encode(json.dumps({'exp':int(self.clock()+TOKEN_TTL_SECONDS),'payload':p},sort_keys=True,separators=(',',':')).encode()).rstrip(b'=')
        return (body+b'.'+base64.urlsafe_b64encode(hmac.new(self.secret,body,hashlib.sha256).digest()).rstrip(b'=')).decode()
    def _verify(self,token,p):
        try:
            b,s=token.encode().split(b'.',1); expected=base64.urlsafe_b64encode(hmac.new(self.secret,b,hashlib.sha256).digest()).rstrip(b'=')
            if not hmac.compare_digest(s,expected): raise ValueError
            obj=json.loads(base64.urlsafe_b64decode(b+b'='*(-len(b)%4)))
            if obj['exp']<self.clock(): raise ValueError('Confirmation token expired')
            if not hmac.compare_digest(self._encoded(obj['payload']),self._encoded(p)): raise ValueError('Inquiry changed after preview')
            return hashlib.sha256(token.encode()).hexdigest()
        except ValueError as e: raise ValueError(str(e) or 'Invalid confirmation token')
        except Exception: raise ValueError('Invalid confirmation token')
    def call(self,name:str,args:dict[str,Any]):
        if name=='get_service_catalog': return {**self._base(),'services':[{'id':'standard','demo_rate':'$45/hour, 3-hour demo minimum'},{'id':'deep','demo_rate':'$65/hour, 4-hour demo minimum'},{'id':'recurring','demo_rate':'$40/hour, weekly demo plan'}],'notice':'Examples only; not an estimate or live availability.'}
        if name=='check_service_area':
            z=str(args.get('zip_code','')).strip()
            if not re.fullmatch(r'\d{5}',z): raise ValueError('A 5-digit ZIP code is required')
            return {**self._base(),'zip_code':z,'in_demo_area':z in DEMO_ZIPS,'notice':'Demo lookup only; a person must confirm the actual address and availability.'}
        if name=='get_service_policy': return {**self._base(),'policy':{'supplies':'Basic supplies are included in this fictional demo. Discuss special materials first.','timing':'No appointment is reserved by this tool.','concerns':'Report concerns promptly; remedies depend on the final human-approved policy.'},'notice':'Not a contract, guarantee, or safety assessment.'}
        if name=='create_cleaning_inquiry':
            p=self._inquiry(args); token=str(args.get('confirmation_token',''))
            if not token: return {**self._base(),'status':'confirmation_required','preview':p,'confirmation_token':self._token(p),'expires_in_seconds':TOKEN_TTL_SECONDS,'notice':'Review the preview. Confirming will create one CRM inquiry; it does not book service.'}
            key=self._verify(token,p)
            with self._confirmation_lock:
                if key in self.completed:return self.completed[key]
                website=self.crm.ensure_website(site_id=SITE['site_id'],organization_name=SITE['name'],website_name=SITE['name'],domain='127.0.0.1:8188',url='http://127.0.0.1:8188/')
                row=self.crm.create_contact(name=p['name'],email=p['email'],phone=p['phone'],status='lead',source='webmcp-classroom-demo',tags=['webmcp','classroom-demo'],notes=f"Service: {p['service']}\nZIP: {p['zip_code']}\n{p['message']}",organization_id=website.get('organization_id'),website_id=website.get('id'))
                ref='BC-'+hashlib.sha256(f"{row.get('id')}:{key}".encode()).hexdigest()[:10].upper()
                result={**self._base(),'status':'created','reference':ref,'notice':'Inquiry received; no service is booked.'}; self.completed[key]=result; return result
        raise ValueError('Unknown or unavailable tool')
