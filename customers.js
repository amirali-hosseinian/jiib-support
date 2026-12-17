'use strict'
// "Customers" tab. Runs in the browser with the signed-in admin's session token (see health.js).
// The database functions jiib_customers_v1 / jiib_metrics_v1 check that the caller is the dashboard admin
// and refuse everyone else, so emails never reach any other account. No service key is used here.
const SEG={
  card_no_txn_24h:{pri:'high',title:'Added a card, never logged anything',why:'No transaction 24 hours after adding a card',
    matters:'This is the biggest leak. They did the hard part (adding a card) and then stopped. A nudge toward SMS auto-logging is the fastest fix.',
    en:'Your bank texts you, JIIB logs it. Set it up in 2 minutes.',fa:'بانکت پیامک می‌زنه، جیب خرجت رو ثبت می‌کنه. تنظیمش دو دقیقه‌ست.'},
  no_sms_48h:{pri:'high',title:'Logging by hand, no SMS automation',why:'Using the app for 48h+ but no bank SMS transaction yet',
    matters:'SMS auto-logging is JIIB’s main value. People who only type by hand tend to quit. Get them onto the automation.',
    en:'Stop typing. Let your bank SMS do it for you.',fa:'دیگه ثبت دستی نکن؛ بذار پیامک بانک این کار رو برات بکنه.'},
  quiet_2d:{pri:'high',title:'Went quiet for 2 days',why:'Logged before, nothing for 2 to 7 days',
    matters:'Habits form or break in the first week. A gentle reminder now can bring them back before they forget JIIB.',
    en:'Any spending today? Take 10 seconds to log it.',fa:'امروز خرجی داشتی؟ ده ثانیه وقت بذار و ثبتش کن.'},
  signup_no_card_24h:{pri:'med',title:'Signed up, no card yet',why:'No card added 24 hours after signup',
    matters:'Without a card there is nothing to track. Adding one takes about a minute.',
    en:'Add your first card to get started. It takes a minute.',fa:'کارت اولت رو اضافه کن؛ فقط یک دقیقه طول می‌کشه.'},
  quiet_7d:{pri:'low',title:'Quiet for a full week',why:'No transaction for 7 days or more',
    matters:'Last win-back try. Send one message, then leave them alone.',
    en:'Your week is waiting. See where your money went.',fa:'هفته‌ات منتظرته؛ ببین پولت کجا رفته.'},
  best:{pri:'win',title:'Best customers',why:'Most active days in the last 30 days, with SMS automation working (top 20)',
    matters:'Your most loyal users. Ask what they love, ask for feedback, and learn who JIIB is really for.',
    en:'Thanks for being one of our most active users! What would make JIIB even better?',fa:'ممنون که از فعال‌ترین کاربرای جیب هستی! چی باعث می‌شه جیب برات بهتر بشه؟'},
  first_sms_txn:{pri:'win',title:'First SMS transaction',why:'Saved their first bank SMS in the last 7 days',
    matters:'The “aha” moment: the setup worked. Celebrate it so they keep going.',
    en:'Your first automatic transaction! Setup worked.',fa:'اولین تراکنش خودکارت ثبت شد! تنظیمات درست کار می‌کنه.'},
  three_active_days:{pri:'win',title:'3 active days',why:'Logged on 3 or more different days',
    matters:'The habit point. People who get here tend to stay.',
    en:'3 days in a row. You are building a habit.',fa:'سه روز پشت سر هم! داری عادتش رو می‌سازی، ادامه بده.'},
  power_users:{pri:'win',title:'10+ transactions',why:'Logged 10 or more transactions',
    matters:'Happy users. The best moment to ask for an App Store review.',
    en:'Enjoying JIIB? A quick App Store review helps a lot.',fa:'از جیب راضی هستی؟ یه نظر توی اپ‌استور خیلی بهمون کمک می‌کنه.'}
}
const ALERTS=['card_no_txn_24h','no_sms_48h','quiet_2d','signup_no_card_24h','quiet_7d']
const WINS=['best','first_sms_txn','three_active_days','power_users']
const PILL={high:'High',med:'Medium',low:'Low',win:'Win'}
const COLUMNS=[
  ['rank','#',u=>u.best_rank,'num'],
  ['email','Email',u=>u.email||''],
  ['signup_at','Signed up',u=>u.signup_at],
  ['seen','Last seen',u=>lastSeen(u)],
  ['cards','Cards',u=>u.cards,'num'],
  ['txns','Transactions',u=>u.txns,'num'],
  ['sms_txns','SMS txns',u=>u.sms_txns,'num'],
  ['active_days','Active days',u=>u.active_days,'num'],
  ['language','Language',u=>u.language||'']
]
let customers=null,stats=null,chosen=null,sortKey='signup_at',sortDir=-1,customersBusy=false
window.customersOpen=false
const lastSeen=u=>[u.last_seen_at,u.last_txn_at].filter(Boolean).sort().at(-1)||null
const day=v=>v?new Date(v).toLocaleDateString('en-US',{timeZone:zone,month:'short',day:'numeric',year:'numeric'}):'—'
const members=key=>customers.users.filter(u=>key==='best'?u.best_rank:u.segments.includes(key))
const pct=(a,b)=>b?Math.round(100*a/b)+'%':'—'
const kids=(parent,...nodes)=>{parent.append(...nodes);return parent}

function resetCustomers(){
  customers=stats=chosen=null
  window.customersOpen=false
  for(const id of ['kpis','funnel','alerts','wins','cerror']) $(id).replaceChildren()
  $('ctable').tHead.replaceChildren();$('ctable').tBodies[0].replaceChildren()
  $('csearch').value=''
  closeDrawer()
  showView('overview',false)
}
window.resetCustomers=resetCustomers

const TITLES={overview:'App health',customers:'Loyalty'}
// Which tab is open lives in the URL (/health#loyalty) so a refresh stays on the same tab.
function applyHash(){showView(location.hash==='#loyalty'?'customers':'overview',false)}
window.applyHash=applyHash
window.addEventListener('hashchange',applyHash)
function showView(name,writeHash=true){
  if(writeHash){
    const hash=name==='customers'?'#loyalty':''
    if(location.hash!==hash) history.replaceState(null,'',location.pathname+location.search+hash)
  }
  $('title').textContent=$('crumb').textContent=TITLES[name]
  document.title='JIIB · '+TITLES[name]
  window.customersOpen=name==='customers'
  $('overview').hidden=name!=='overview'
  $('customers').hidden=name!=='customers'
  for(const b of document.querySelectorAll('[data-view]')) b.setAttribute('aria-pressed',String(b.dataset.view===name))
  if(window.customersOpen&&!customers) loadCustomers()
}
for(const b of document.querySelectorAll('[data-view]')) b.onclick=()=>showView(b.dataset.view)

async function loadCustomers(){
  if(!session||customersBusy) return
  const token=session
  customersBusy=true
  try{
    const [people,m]=await Promise.all([
      api('/rest/v1/rpc/jiib_customers_v1',token,{}).then(r=>r.json()),
      api('/rest/v1/rpc/jiib_metrics_v1',token,{}).then(r=>r.json()).catch(()=>null)
    ])
    if(session!==token) return
    if(!Array.isArray(people?.users)) throw new Error()
    customers=people;stats=m
    $('cerror').textContent=''
    drawKpis();drawFunnel();drawRows()
    $('cinfo').hidden=!(stats&&(stats.first_sms_txn===0||members('best').length===0))
    if(chosen) drawDrawer()
  }catch(e){
    if(session===token) $('cerror').textContent=e.status===403?'This account does not have access to customer data.':'Could not load customers. Try Refresh.'
  }finally{customersBusy=false}
}
window.loadCustomers=loadCustomers

function kpi(label,value,sub,cls){
  const d=element('div','','kpi'+(cls?' '+cls:''))
  d.append(element('span',label),element('b',value))
  if(sub) d.append(element('small',sub))
  return d
}
function drawKpis(){
  const box=$('kpis');box.replaceChildren()
  const m=stats
  if(!m) return
  const ret=k=>m.retention?.[k]?pct(m.retention[k].returned,m.retention[k].eligible):'—'
  const r=kpi('Retention','', '','wide')
  r.querySelector('b').remove()
  const mini=element('div','','mini')
  for(const [l,k] of [['D1','d1'],['D7','d7'],['D30','d30']]){
    const x=element('div','');x.append(element('span',l),element('b',ret(k)));mini.append(x)
  }
  r.append(mini)
  box.append(
    kpi('Users',fmt(m.registered),'signed up in total'),
    kpi('DAU / WAU',fmt(m.dau)+' / '+fmt(m.wau),'daily / weekly active'),
    kpi('Activation',pct(m.with_txn,m.with_card),fmt(m.with_txn)+' of '+fmt(m.with_card)+' with a card logged'),
    r,
    kpi('Push allowed',fmt(m.push_allowed),pct(m.push_allowed,m.registered)+' of users'))
}

function drawFunnel(){
  const box=$('funnel');box.replaceChildren()
  const m=stats
  if(!m) return
  const steps=[['Signed up',m.registered],['Added a card',m.with_card],['First transaction',m.with_txn],['3+ active days',m.three_active_days],['SMS working',m.first_sms_txn]]
  steps.forEach(([label,n],i)=>{
    if(i>0){
      const prev=steps[i-1][1]
      const drop=prev?Math.round(100*(prev-n)/prev):0
      const d=element('div','','fdrop');if(i===steps.length-1&&n===0){d.append(element('span','SMS data starts with the next app update','soon'))}
      else d.append(element('span','−'+drop+'% drop-off'))
      box.append(d)
    }
    const row=element('div','','fstep')
    const track=element('div','','ftrack'),bar=element('div','','fbar')
    bar.style.width=(steps[0][1]?Math.max(0,100*n/steps[0][1]):0)+'%'
    track.append(bar)
    row.append(element('span',label),track,element('b',fmt(n)))
    box.append(row)
  })
}

function listRow(key){
  const s=SEG[key],n=members(key).length
  const row=element('div','','arow '+s.pri)
  const text=element('div','');text.append(element('h3',s.title),element('p',s.why))
  const btn=element('button','View people →')
  btn.onclick=()=>openDrawer(key)
  row.append(element('span',PILL[s.pri],'pill '+s.pri),text,element('div',fmt(n),'n'),btn)
  return row
}
function drawRows(){
  for(const [id,keys] of [['alerts',ALERTS],['wins',WINS]]){
    const box=$(id);box.replaceChildren()
    const full=keys.filter(k=>members(k).length>0),empty=keys.filter(k=>!members(k).length)
    for(const k of full) box.append(listRow(k))
    if(empty.length) box.append(element('div','All clear: '+empty.length+' more ('+empty.map(k=>SEG[k].title.toLowerCase()).join(', ')+')','clear'))
  }
}

// ---- drawer ----
function openDrawer(key){
  chosen=key
  sortKey=key==='best'?'rank':'signup_at';sortDir=key==='best'?1:-1
  $('csearch').value=''
  $('scrim').hidden=$('drawer').hidden=false
  document.body.classList.add('locked')
  drawDrawer()
  $('drawer').querySelector('.dbody').scrollTop=0
  $('dclose').focus()
}
function closeDrawer(){
  chosen=null
  $('scrim').hidden=$('drawer').hidden=true
  document.body.classList.remove('locked')
}
$('dclose').onclick=closeDrawer
$('scrim').onclick=closeDrawer
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&chosen) closeDrawer()})

function rows(){
  const q=$('csearch').value.trim().toLowerCase()
  const col=COLUMNS.find(c=>c[0]===sortKey)
  return members(chosen).filter(u=>!q||(u.email||'').toLowerCase().includes(q)||(u.username||'').toLowerCase().includes(q)).sort((a,b)=>{
    const x=col[2](a),y=col[2](b)
    if(x==null&&y==null) return 0
    if(x==null) return 1
    if(y==null) return -1
    return (x>y?1:x<y?-1:0)*sortDir
  })
}
async function copy(text,btn,label){
  try{await navigator.clipboard.writeText(text);btn.textContent='Copied'}catch{btn.textContent='Copy failed'}
  setTimeout(()=>btn.textContent=label,1500)
}
function drawDrawer(){
  if(!chosen||!customers) return
  const s=SEG[chosen]
  $('dtitle').textContent=s.title
  $('dcount').textContent=fmt(members(chosen).length)+' people'
  $('dwhy').textContent=s.matters
  $('men').textContent=s.en
  $('mfa').textContent=s.fa
  $('cpen').onclick=e=>copy(s.en,e.target,'Copy')
  $('cpfa').onclick=e=>copy(s.fa,e.target,'Copy')
  const head=document.createElement('tr')
  for(const [key,label,,cls] of COLUMNS){
    if(key==='rank'&&chosen!=='best') continue
    const th=element('th',label,(cls||'')+(key==='email'?' sticky':''))
    if(key===sortKey) th.setAttribute('aria-sort',sortDir>0?'ascending':'descending')
    th.onclick=()=>{sortDir=key===sortKey?-sortDir:(cls==='num'?-1:1);sortKey=key;drawDrawer()}
    head.append(th)
  }
  head.append(element('th',''))
  $('ctable').tHead.replaceChildren(head)
  const list=rows(),body=$('ctable').tBodies[0]
  body.replaceChildren()
  for(const u of list){
    const tr=document.createElement('tr')
    for(const [key,,get,cls] of COLUMNS){
      if(key==='rank'&&chosen!=='best') continue
      const v=get(u)
      const td=element('td',key==='signup_at'||key==='seen'?day(v):v==null||v===''?'—':String(v),cls||(key==='email'?'email sticky':''))
      if(key==='email') td.title=u.email||''
      tr.append(td)
    }
    const td=document.createElement('td'),btn=element('button','Copy email','copy')
    btn.onclick=()=>copy(u.email||'',btn,'Copy email')
    td.append(btn);tr.append(td);body.append(tr)
  }
  $('ccount').textContent=list.length+' of '+members(chosen).length+' people'
}
$('csearch').oninput=()=>drawDrawer()
$('callmail').onclick=e=>{if(chosen) copy(rows().map(u=>u.email).filter(Boolean).join(', '),e.target,'Copy all emails')}

const csvCell=v=>{
  let t=v==null?'':String(v)
  if(/^[=+\-@\t\r]/.test(t)) t="'"+t   // stop spreadsheets from running a cell as a formula
  return /[",\n]/.test(t)?'"'+t.replaceAll('"','""')+'"':t
}
$('cexport').onclick=()=>{
  if(!chosen) return
  const cols=COLUMNS.filter(c=>c[0]!=='rank'||chosen==='best')
  const iso=v=>v?new Date(v).toISOString():''
  const lines=[cols.map(c=>c[1]).join(',')]
  for(const u of rows()) lines.push(cols.map(([k,,get])=>csvCell(k==='signup_at'||k==='seen'?iso(get(u)):get(u))).join(','))
  const url=URL.createObjectURL(new Blob(['﻿'+lines.join('\n')],{type:'text/csv'}))
  const a=document.createElement('a')
  a.href=url;a.download='jiib-'+chosen+'-'+new Date().toISOString().slice(0,10)+'.csv'
  document.body.append(a);a.click();a.remove()
  setTimeout(()=>URL.revokeObjectURL(url),1000)
}
