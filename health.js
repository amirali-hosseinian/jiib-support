'use strict'
const $ = id => document.getElementById(id)
const base = 'https://pvcskreqzrmhriiigllr.supabase.co'
const zone = 'Asia/Tehran'
const fmt = n => n.toLocaleString('en-US')
const clock = value => new Date(value).toLocaleTimeString('en-GB',{timeZone:zone,hour:'2-digit',minute:'2-digit'})
const date = value => new Date(value).toLocaleDateString('en-US',{timeZone:zone,month:'short',day:'numeric'})
const element = (tag,text,cls) => {
  const node=document.createElement(tag)
  node.textContent=text
  if(cls) node.className=cls
  return node
}
function svg(tag,attrs,parent,text){
  const node=document.createElementNS('http://www.w3.org/2000/svg',tag)
  for(const [k,v] of Object.entries(attrs)) node.setAttribute(k,v)
  if(text!==undefined) node.textContent=text
  parent.append(node)
  return node
}
for(let i=0;i<34;i++){
  svg('path',{d:`M-20 ${70+5*i} C170 ${-100+13*i},360 ${330-8*i},570 ${95+5*i}`,fill:'none',stroke:'#9edbc3','stroke-opacity':.27},$('waves'))
}
let session=null, snapshot=null, days=7, key='active', busy=false, expiry
const labels={active:'Active users',signups:'Signups',transactions:'Transactions'}
const request=async (url,options={})=>{
  const result=await fetch(url,{...options,signal:AbortSignal.timeout(12000),credentials:'omit',cache:'no-store',redirect:'error'})
  if(!result.ok) throw Object.assign(new Error('Request failed'),{status:result.status})
  return result
}
function api(path,token,body){
  const headers={apikey:publishableKey,'Content-Type':'application/json'}
  if(token) headers.Authorization='Bearer '+token
  return request(base+path,{headers,method:body?'POST':'GET',body:body&&JSON.stringify(body)})
}
function logout(message=''){
  const old=session
  session=null
  snapshot=null
  clearTimeout(expiry)
  if(old) api('/auth/v1/logout?scope=local',old,{}).catch(()=>{})
  $('board').hidden=$('exit').hidden=true
  $('access').hidden=$('gate').hidden=false
  for(const id of ['metrics','plot','setup','usage','caption','summary','checks','time','notice']) $(id).replaceChildren()
  if(window.resetCustomers) resetCustomers()
  $('error').textContent=message
  $('login').reset()
}
$('exit').onclick=()=>logout()
window.addEventListener('pagehide',()=>{if(session) logout()})
$('login').onsubmit=async event=>{
  event.preventDefault()
  if(busy||session||$('enter').disabled) return
  const fields=event.target.elements
  $('enter').disabled=true
  $('error').textContent='Signing in…'
  try{
    const response=await api('/auth/v1/token?grant_type=password',null,{email:fields.email.value.trim(),password:fields.password.value})
    const data=await response.json()
    if(!data.access_token) throw new Error()
    session=data.access_token
    expiry=setTimeout(()=>logout('Session expired. Please sign in again.'),Math.min(3600,data.expires_in||3600)*1000)
    await update()
  }catch(e){
    $('error').textContent=e.status===400?'Check your email and password.':e.status===429?'Too many attempts. Try again later.':'Could not reach JIIB. Please try again.'
  }finally{
    fields.password.value=''
    $('enter').disabled=false
  }
}
$('enter').disabled=false
function row(name,value){
  const r=element('div','','reading')
  r.append(element('span',name),element('b',value))
  return r
}
function render(data){
  snapshot=data
  $('metrics').replaceChildren()
  for(const [title,value,sub] of [
    ['Active today',data.dau,'Since midnight in Tehran'],
    ['Weekly active',data.wau,'Last 7 days'],
    ['Monthly active',data.mau,'Last 30 days'],
    ['Registered users',data.total,'+'+fmt(data.series.at(-1).signups)+' today']
  ]){
    const card=element('div','','metric')
    card.append(element('span',title),element('b',fmt(value)),element('small',sub))
    $('metrics').append(card)
  }
  $('setup').replaceChildren()
  for(const [title,value] of [['Created an environment',data.environments],['Added a card',data.cards],['Logged a non-recurring transaction',data.activated]]){
    const group=element('div','','row')
    group.append(element('span',title),element('b',fmt(value)+' / '+fmt(data.total)))
    const meter=element('progress','')
    meter.max=data.total||1
    meter.value=value
    meter.setAttribute('aria-label',title)
    $('setup').append(group,meter)
  }
  $('usage').replaceChildren(row('Today',fmt(data.series.at(-1).transactions)),
    row('Last 7 days',fmt(data.series.slice(-7).reduce((n,d)=>n+d.transactions,0))),
    row('All time',fmt(data.volume)),row('Latest record',data.latest?date(data.latest)+' · '+clock(data.latest):'None yet'))
  chart()
}
function chart(){
  if(!snapshot) return
  const data=snapshot.series.slice(-days),plot=$('plot')
  plot.replaceChildren()
  const w=Math.max(270,plot.clientWidth),h=194,left=29,right=w-19
  const step=Math.max(1,Math.ceil(Math.max(...data.map(p=>p[key]))/4))
  const x=i=>left+(right-left)*i/(days-1),y=n=>h-10-n*42/step
  const root=svg('svg',{viewBox:`0 0 ${w} ${h+20}`,'aria-label':'Daily '+labels[key]+' for '+days+' days'},plot)
  const gradient=svg('linearGradient',{id:'shade',x1:0,x2:0,y1:0,y2:1},svg('defs',{},root))
  svg('stop',{offset:'0%','stop-color':'#75d9a1','stop-opacity':.48},gradient)
  svg('stop',{offset:'100%','stop-color':'#75d9a1','stop-opacity':.04},gradient)
  for(let i=0;i<=4;i++){
    svg('line',{x1:left,x2:right,y1:y(i*step),y2:y(i*step),stroke:'#dfe8df','stroke-dasharray':'4 4'},root)
    svg('text',{x:left-8,y:y(i*step)+4,'text-anchor':'end'},root,i*step)
  }
  const line='M'+data.map((d,i)=>x(i)+' '+y(d[key])).join(' L')
  svg('path',{d:line+' L'+right+' '+y(0)+' L'+left+' '+y(0)+' Z',fill:'url(#shade)'},root)
  svg('path',{d:line,stroke:'#13775b','stroke-width':2.8,'stroke-linejoin':'round',fill:'none'},root)
  const focus=svg('circle',{r:5,fill:'#14765c',stroke:'white','stroke-width':2},root)
  function show(i){
    focus.setAttribute('cx',x(i))
    focus.setAttribute('cy',y(data[i][key]))
    $('caption').replaceChildren(element('span',date(data[i].day)+(i===days-1?' · Today':'')),element('b',labels[key]+' · '+fmt(data[i][key])))
  }
  const ticks=w<450?3:6
  for(let j=0;j<=ticks;j++){
    const i=Math.round(j*(days-1)/ticks)
    svg('text',{x:x(i),y:h+14,'text-anchor':'middle'},root,date(data[i].day))
  }
  const dx=x(1)-left
  data.forEach((d,i)=>{
    const hit=svg('rect',{x:Math.max(left-8,x(i)-dx/2),y:0,width:dx/2+(i===0?Math.min(dx/2,8):i===days-1?Math.min(dx/2,12):dx/2),height:h,fill:'transparent',tabindex:0,role:'img','aria-label':date(d.day)+' '+labels[key]+' '+d[key]},root)
    hit.onpointerenter=hit.onfocus=hit.onclick=()=>show(i)
  })
  show(days-1)
}
for(const button of document.querySelectorAll('[data-key],[data-days]')){
  button.onclick=()=>{
    for(const sib of button.parentElement.children) sib.setAttribute('aria-pressed',String(sib===button))
    if(button.dataset.key) key=button.dataset.key
    else days=Number(button.dataset.days)
    chart()
  }
}
window.addEventListener('resize',chart)
async function probe(name,fn){
  const start=performance.now()
  try{return {name,value:await fn(),ms:Math.round(performance.now()-start)}}
  catch(error){return {name,error}}
}
async function page(path,marker){
  const html=await (await request(path)).text()
  if(!html.includes(marker)) throw new Error()
  return true
}
async function update(){
  if(!session||busy) return
  const token=session
  busy=$('refresh').disabled=true
  $('refresh').textContent='Checking…'
  try{
    const checks=await Promise.all([
      probe('Database API',async()=>{const v=await (await api('/rest/v1/rpc/jiib_health_v1',token,{})).json()
        if(v?.series?.length!==30||!Number.isInteger(v.total)) throw new Error()
        return v}),
      probe('Authentication',async()=>{const u=await (await api('/auth/v1/user',token)).json();if(!u.id)throw new Error();return true}),
      probe('Website',()=>page('/','JIIB')),
      probe('Password reset page',()=>page('/resetpassword','id="request"'))
    ])
    if(session!==token)return
    const db=checks[0]
    if(checks.some(c=>c.error?.status===401))return logout('Session expired. Sign in again.')
    if(db.error?.status===403)return logout('This account does not have dashboard access.')
    if(db.error&&!snapshot)return logout('Dashboard unavailable. Check your connection and try again.')
    $('gate').hidden=$('access').hidden=true
    $('board').hidden=$('exit').hidden=false
    if(window.applyHash) applyHash()
    $('error').textContent=''
    if(!db.error)render(db.value)
    if(window.customersOpen&&window.loadCustomers) loadCustomers()
    $('time').textContent='Data at '+clock(snapshot.at)+' Tehran'
    $('checks').replaceChildren()
    const passed=checks.filter(c=>!c.error).length
    $('notice').textContent=db.error?'Database check failed. Showing the last successful snapshot from '+date(snapshot.at)+' at '+clock(snapshot.at)+'.':passed<checks.length?'One or more checks failed. Check your connection and refresh.':''
    $('summary').className=passed===checks.length?'ok':'bad'
    $('summary').textContent=passed+' / '+checks.length+' passed'
    for(const c of checks){
      const r=row(c.name,c.error?'Failed '+(c.error.status||''):c.ms+' ms · OK')
      r.lastChild.className=c.error?'bad':'ok'
      $('checks').append(r)
    }
  }finally{
    busy=$('refresh').disabled=false
    $('refresh').textContent='↻  Refresh'
  }
}
$('refresh').onclick=update
setInterval(()=>{if(!document.hidden)update()},60000)
document.addEventListener('visibilitychange',()=>{if(!document.hidden)update()})
