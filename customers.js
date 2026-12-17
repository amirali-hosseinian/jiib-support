'use strict'
// "Customers" tab. Runs in the browser with the signed-in admin's session token (see health.js).
// The database function jiib_customers_v1 checks that the caller is the dashboard admin and
// refuses everyone else, so emails never reach any other account. No service key is used here.
const SEGMENTS=[
  {key:'best',pri:'best',title:'Best customers',sub:'Most active days in 30 days, SMS automation working. Top 20'},
  {key:'card_no_txn_24h',pri:'high',title:'Card added, no transaction',sub:'No transaction 24h after adding a card'},
  {key:'no_sms_48h',pri:'high',title:'No SMS automation',sub:'Using the app 48h+, no SMS transaction'},
  {key:'quiet_2d',pri:'high',title:'Went quiet (2 days)',sub:'No transaction for 2–7 days'},
  {key:'signup_no_card_24h',pri:'med',title:'Signed up, no card',sub:'No card 24h after signup'},
  {key:'first_sms_txn',pri:'med',title:'First SMS transaction',sub:'Saved a bank SMS in the last 7 days'},
  {key:'three_active_days',pri:'med',title:'3 active days',sub:'Habit point reached'},
  {key:'quiet_7d',pri:'low',title:'Quiet for 7 days',sub:'Last win-back try'},
  {key:'power_users',pri:'low',title:'10+ transactions',sub:'Happy users: ask for a review'}
]
const COLUMNS=[
  ['rank','#',u=>u.best_rank,'num'],
  ['email','Email',u=>u.email||''],
  ['signup_at','Signed up',u=>u.signup_at],
  ['seen','Last seen',u=>lastSeen(u)],
  ['cards','Cards',u=>u.cards,'num'],
  ['txns','Transactions',u=>u.txns,'num'],
  ['sms_txns','SMS transactions',u=>u.sms_txns,'num'],
  ['active_days','Active days',u=>u.active_days,'num'],
  ['language','Language',u=>u.language||'']
]
let customers=null,chosen=null,sortKey='signup_at',sortDir=-1,customersBusy=false
window.customersOpen=false
const lastSeen=u=>[u.last_seen_at,u.last_txn_at].filter(Boolean).sort().at(-1)||null
const day=v=>v?new Date(v).toLocaleDateString('en-US',{timeZone:zone,month:'short',day:'numeric',year:'numeric'}):'—'
const members=key=>customers.users.filter(u=>key==='best'?u.best_rank:u.segments.includes(key))

function resetCustomers(){
  customers=chosen=null
  window.customersOpen=false
  for(const id of ['cmetrics','segments','cerror']) $(id).replaceChildren()
  $('ctable').tHead.replaceChildren();$('ctable').tBodies[0].replaceChildren()
  $('clist').hidden=true
  $('csearch').value=''
  showView('overview')
}
window.resetCustomers=resetCustomers

function showView(name){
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
    const [people,stats]=await Promise.all([
      api('/rest/v1/rpc/jiib_customers_v1',token,{}).then(r=>r.json()),
      api('/rest/v1/rpc/jiib_metrics_v1',token,{}).then(r=>r.json()).catch(()=>null)
    ])
    if(session!==token) return
    if(!Array.isArray(people?.users)) throw new Error()
    customers=people
    $('cerror').textContent=''
    drawMetrics(stats)
    drawSegments()
    if(chosen) drawList()
  }catch(e){
    if(session===token) $('cerror').textContent=e.status===403?'This account does not have access to customer data.':'Could not load customers. Try Refresh.'
  }finally{customersBusy=false}
}
window.loadCustomers=loadCustomers

function drawMetrics(m){
  const box=$('cmetrics');box.replaceChildren()
  if(!m) return
  const pct=(a,b)=>b?Math.round(100*a/b)+'%':'—'
  const ret=k=>m.retention?.[k]?pct(m.retention[k].returned,m.retention[k].eligible):'—'
  const cards=[
    ['SMS setup finished',fmt(m.sms_setup_done),'guide completed'],
    ['First SMS transaction',fmt(m.first_sms_txn),'users'],
    ['Activation',pct(m.with_txn,m.with_card),fmt(m.with_txn)+' of '+fmt(m.with_card)+' with a card'],
    ['3+ active days',fmt(m.three_active_days),'users'],
    ['Retention D1 / D7 / D30',ret('d1')+' / '+ret('d7')+' / '+ret('d30'),'came back on that day'],
    ['DAU / WAU',fmt(m.dau)+' / '+fmt(m.wau),'opened or logged'],
    ['Push allowed',fmt(m.push_allowed),'of '+fmt(m.registered)+' users']
  ]
  for(const [t,v,s] of cards){
    const d=element('div','');d.append(element('span',t),element('b',v),element('small',s));box.append(d)
  }
}

function drawSegments(){
  const box=$('segments');box.replaceChildren()
  for(const s of SEGMENTS){
    const b=element('button','','seg '+s.pri)
    b.setAttribute('aria-pressed',String(chosen===s.key))
    b.append(element('b',fmt(members(s.key).length)),element('span',s.title),element('small',s.sub))
    b.onclick=()=>{chosen=s.key;sortKey=s.key==='best'?'rank':'signup_at';sortDir=s.key==='best'?1:-1;drawSegments();drawList()}
    box.append(b)
  }
}

function rows(){
  const q=$('csearch').value.trim().toLowerCase()
  const col=COLUMNS.find(c=>c[0]===sortKey)
  const list=members(chosen).filter(u=>!q||(u.email||'').toLowerCase().includes(q)||(u.username||'').toLowerCase().includes(q))
  return list.sort((a,b)=>{
    const x=col[2](a),y=col[2](b)
    if(x==null&&y==null) return 0
    if(x==null) return 1
    if(y==null) return -1
    return (x>y?1:x<y?-1:0)*sortDir
  })
}

function drawList(){
  const s=SEGMENTS.find(x=>x.key===chosen)
  $('clist').hidden=false
  $('ctitle').textContent=s.title
  $('cdesc').textContent=s.sub
  const head=document.createElement('tr')
  for(const [key,label,,cls] of COLUMNS){
    if(key==='rank'&&chosen!=='best') continue
    const th=element('th',label,cls||'')
    if(key===sortKey) th.setAttribute('aria-sort',sortDir>0?'ascending':'descending')
    th.onclick=()=>{sortDir=key===sortKey?-sortDir:(cls==='num'?-1:1);sortKey=key;drawList()}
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
      const td=element('td',key==='signup_at'||key==='seen'?day(v):v==null||v===''?'—':String(v),cls||(key==='email'?'email':''))
      if(key==='email') td.title=u.email||''
      tr.append(td)
    }
    const td=document.createElement('td'),btn=element('button','Copy email','copy')
    btn.onclick=async()=>{try{await navigator.clipboard.writeText(u.email||'');btn.textContent='Copied'}catch{btn.textContent='Copy failed'};setTimeout(()=>btn.textContent='Copy email',1500)}
    td.append(btn);tr.append(td);body.append(tr)
  }
  $('ccount').textContent=list.length+' of '+members(chosen).length+' users'
}
$('csearch').oninput=()=>{if(chosen) drawList()}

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
