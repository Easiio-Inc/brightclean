const button=document.querySelector('.menu-btn');
const nav=document.querySelector('.mobile-nav');
button?.addEventListener('click',()=>{const open=button.getAttribute('aria-expanded')==='true';button.setAttribute('aria-expanded',String(!open));nav.classList.toggle('open',!open)});
nav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');button.setAttribute('aria-expanded','false')}));
document.querySelectorAll('details').forEach(item=>item.addEventListener('toggle',()=>{if(item.open)document.querySelectorAll('details').forEach(other=>{if(other!==item)other.open=false})}));

const API='http://127.0.0.1:8199';
const pretty=value=>JSON.stringify(value,null,2);
async function api(path,body){const response=await fetch(API+path,{method:body?'POST':'GET',headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined});const value=await response.json();if(!response.ok)throw new Error(value.error||'Demo API request failed');return value}
const fileInput=document.querySelector('#vision-file'),preview=document.querySelector('#vision-preview'),visionRun=document.querySelector('#vision-run'),visionResult=document.querySelector('#vision-result');
fileInput?.addEventListener('change',()=>{const file=fileInput.files?.[0];if(!file)return;const allowed=['image/jpeg','image/png','image/webp'];if(!allowed.includes(file.type)||file.size>4*1024*1024){visionResult.textContent='Choose a JPEG, PNG, or WebP image no larger than 4 MiB.';visionRun.disabled=true;return}preview.src=URL.createObjectURL(file);preview.hidden=false;visionRun.disabled=false;visionResult.textContent='Ready. The result will describe only visible details.'});
visionRun?.addEventListener('click',async()=>{const file=fileInput.files?.[0];if(!file)return;visionRun.disabled=true;visionResult.textContent='Analyzing…';try{const data=await new Promise((resolve,reject)=>{const r=new FileReader();r.onload=()=>resolve(String(r.result).split(',')[1]);r.onerror=reject;r.readAsDataURL(file)});const value=await api('/api/demo/image',{mime_type:file.type,data});visionResult.textContent=`Provider: ${value.provider}\nConfidence: ${value.confidence}\n\nVisible observations\n• ${value.observations.join('\n• ')}\n\nLimitations\n• ${value.limitations.join('\n• ')}\n\n${value.safety_note}`}catch(error){visionResult.textContent=error.message}finally{visionRun.disabled=false}});
const toolResult=document.querySelector('#tool-result');
document.querySelectorAll('[data-tool]').forEach(el=>el.addEventListener('click',async()=>{const name=el.dataset.tool,args=name==='check_service_area'?{zip_code:document.querySelector('#tool-zip').value}:{};toolResult.textContent='Calling fixed demo tool…';try{toolResult.textContent=pretty(await api('/api/demo/tool-call',{name,arguments:args}))}catch(error){toolResult.textContent=error.message}}));
const inquiryForm=document.querySelector('#inquiry-form'),confirmButton=document.querySelector('#inquiry-confirm');let pending=null;
inquiryForm?.addEventListener('submit',async event=>{event.preventDefault();const arguments=Object.fromEntries(new FormData(inquiryForm));toolResult.textContent='Creating preview (no CRM write)…';confirmButton.hidden=true;try{const value=await api('/api/demo/tool-call',{name:'create_cleaning_inquiry',arguments});pending={...arguments,confirmation_token:value.confirmation_token};toolResult.textContent=pretty({...value,confirmation_token:'[signed token hidden in classroom UI]'});confirmButton.hidden=false}catch(error){pending=null;toolResult.textContent=error.message}});
confirmButton?.addEventListener('click',async()=>{if(!pending)return;confirmButton.disabled=true;toolResult.textContent='Submitting the confirmed inquiry…';try{const value=await api('/api/demo/tool-call',{name:'create_cleaning_inquiry',arguments:pending});toolResult.textContent=pretty(value);confirmButton.hidden=true;pending=null}catch(error){toolResult.textContent=error.message}finally{confirmButton.disabled=false}});

const aiLab=document.querySelector('#ai-demo');
if(aiLab&&'IntersectionObserver' in window){
  const labObserver=new IntersectionObserver(entries=>{
    document.body.classList.toggle('ai-lab-in-view',entries.some(entry=>entry.isIntersecting));
  },{threshold:.08});
  labObserver.observe(aiLab);
}
