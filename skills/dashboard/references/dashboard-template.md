# Dashboard page template

The fixed design of the MDM dashboard. Copy everything inside the html code block below, exactly as it is, into `00 Start Here/Dashboard.html` (without the fence lines). Only the JSON between the `mdm-data` script tags changes for each business; the sample data in it is marked `"sample": true` and is always replaced.

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MDM business dashboard</title>
<meta name="claude:search" content="A business roadmap dashboard for a Market Domination Mastery participant. It shows the MDM roadmap from business setup to events as a track of stations, this week's to-dos, missing information, the status of each marketing agent and connection, and recent activity. Black and white with one blue accent, like a progress board or project tracker.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0a0a0a);--ink:light-dark(#0a0a0a,#f4f4f4);--soft:light-dark(#5b5f66,#a9adb3);--line:light-dark(#e3e5e8,#2a2c30);--panel:light-dark(#f5f6f7,#151618);--blue:#0071bc;--blue2:light-dark(#0071bc,#3fa2e6);--red:light-dark(#c2261b,#ff6b5e)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}
h1,h2{font-family:"Inter Tight",Inter,system-ui,sans-serif;line-height:1.05;margin:0}
h1{font-size:clamp(32px,5vw,50px);font-weight:700}
h2{font-size:22px;font-weight:700;margin-bottom:14px}
.band{padding-block:clamp(28px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1240px;margin:0 auto}
.top{background:#0a0a0a;color:#fff}
.top .sub{color:#b9bcc2;margin:10px 0 0;font-size:16px}
.now{margin-top:22px;display:flex;flex-wrap:wrap;gap:10px 18px;align-items:baseline}
.now b{font-size:15px;color:#b9bcc2;font-weight:500}
.now span{font-size:20px;font-weight:600}
.scroll{overflow-x:auto}
.track{display:grid;grid-template-columns:repeat(var(--n),minmax(92px,1fr));margin-top:34px;padding-bottom:6px;min-width:calc(var(--n)*92px)}
.st{position:relative;text-align:center;padding:0 4px}
.st::before{content:"";position:absolute;top:17px;left:-50%;width:100%;height:3px;background:#3a3d42}
.st:first-child::before{display:none}
.st.done::before,.st.cur::before{background:#fff}
.dot{position:relative;z-index:1;width:37px;height:37px;margin:0 auto;border-radius:50%;border:3px solid #3a3d42;background:#0a0a0a;display:grid;place-items:center;font:600 13px Inter,sans-serif;color:#8b8f96}
.done .dot{background:#fff;border-color:#fff;color:#0a0a0a}
.cur .dot{border-color:var(--blue);background:var(--blue);color:#fff;box-shadow:0 0 0 6px rgba(0,113,188,.35)}
.skip .dot{border-style:dashed}
.st p{margin:10px 0 0;font-size:13px;line-height:1.3;color:#d7d9dc}
.st small{display:block;color:#8b8f96;font-size:13px}
.cur p{color:#fff;font-weight:600}
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:0;border-bottom:1px solid var(--line)}
.fig{padding:22px 18px 22px 0}
.fig strong{display:block;font:700 clamp(34px,5vw,48px)/1 "Inter Tight",Inter,sans-serif}
.fig span{color:var(--soft);font-size:15px}
.fig.hot strong{color:var(--blue2)}
.grid{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:clamp(24px,4vw,56px)}
@media(max-width:820px){.grid{grid-template-columns:minmax(0,1fr)}}
ul{list-style:none;margin:0;padding:0}
.todo li{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:4px 12px;padding:12px 0;border-top:1px solid var(--line);align-items:start}
.todo li:last-child{border-bottom:1px solid var(--line)}
.box{width:18px;height:18px;border:2px solid var(--soft);border-radius:4px;margin-top:3px}
.todo .meta{grid-column:2/4;color:var(--soft);font-size:14px}
.due{font-size:14px;font-weight:600;white-space:nowrap}
.late{color:var(--red)}
.miss li{padding:10px 0;border-top:1px solid var(--line);font-size:15px}
.miss li span{display:block;color:var(--soft);font-size:13px}
.more{color:var(--soft);font-size:14px;margin-top:10px}
.agents{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.ag{background:var(--panel);border-radius:10px;padding:16px}
.ag h3{margin:0;font:700 17px/1.2 "Inter Tight",Inter,sans-serif}
.ag .id{color:var(--soft);font-size:13px}
.pill{display:inline-block;margin-top:10px;padding:2px 10px;border-radius:99px;font-size:13px;font-weight:600;border:1px solid var(--line)}
.pill.active{background:var(--blue);color:#fff;border-color:var(--blue)}
.pill.paused{border-style:dashed}
.ag p{margin:8px 0 0;font-size:14px;color:var(--soft)}
.ag p b{color:var(--ink);font-weight:600}
.conn{display:flex;flex-wrap:wrap;gap:10px}
.conn li{padding:8px 14px;border-radius:99px;border:1px solid var(--line);font-size:14px}
.conn li.on{border-color:var(--blue2);color:var(--blue2);font-weight:600}
.log li{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px;padding:9px 0;border-top:1px solid var(--line);font-size:15px}
.log time{color:var(--soft);font-size:14px}
.sec{border-top:1px solid var(--line)}
.empty{color:var(--soft)}
.foot{color:var(--soft);font-size:13px}
</style>
</head>
<body>
<header class="band top"><div class="wrap">
<h1 id="biz">Your business</h1>
<p class="sub" id="sub">MDM roadmap</p>
<div class="now" id="now"></div>
<div class="scroll"><div class="track" id="track"></div></div>
</div></header>

<section class="band"><div class="wrap">
<div class="figs" id="figs"></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap grid">
<div><h2>Open to-dos</h2><ul class="todo" id="todos"></ul></div>
<div><h2>Missing information</h2><ul class="miss" id="miss"></ul><p class="more" id="missMore"></p></div>
</div></section>

<section class="band sec"><div class="wrap">
<h2>Agents</h2><div class="agents" id="agents"></div>
</div></section>

<section class="band sec"><div class="wrap grid">
<div><h2>Recent activity</h2><ul class="log" id="log"></ul></div>
<div><h2>Connections</h2><ul class="conn" id="conn"></ul></div>
</div></section>

<footer class="band sec"><div class="wrap foot" id="foot"></div></footer>

<!-- MDM-DATA-START: the CEO replaces only the JSON between these two markers. Inside it, write "<\/" for every "</". -->
<script id="mdm-data" type="application/json">
{"sample":true,"business":"Sample Bakery, Jaipur","updated":"2026-12-21 18:30","now":{"stage":"Module 4, Pricing and Offer","next_step":"Finish the offer stack with the owner","next_sitting":"Sitting P3"},
"roadmap":[{"id":"S","label":"Business setup","status":"done","date":"2026-12-02"},{"id":"C","label":"Connections","status":"done","date":"2026-12-03"},{"id":"2","label":"Profit market","status":"done","date":"2026-12-08"},{"id":"3","label":"Ideal customer","status":"done","date":"2026-12-14"},{"id":"4","label":"Pricing and offer","status":"in progress"},{"id":"5","label":"Goals","status":"not started"},{"id":"6","label":"Funnel","status":"not started"},{"id":"7","label":"Messages","status":"not started"},{"id":"8","label":"Collaterals","status":"not started"},{"id":"9","label":"Events","status":"not started"}],
"todos":[{"task":"Send the 4 interview questions to 3 regular customers","who":"Owner","due":"2026-12-23","from":"Module 3"},{"task":"Take 10 photos of the counter and the kitchen","who":"Team","due":"2026-12-24","from":"A3 Instagram"},{"task":"Ask 2 happy customers for a written review","who":"Owner","due":"2026-12-27","from":"Module 8"}],
"decisions_open":2,"missing_total":7,"missing":[{"item":"Logo file in PNG","file":"04 Brand Kit"},{"item":"Prices of the party-order menu","file":"02 Products & Offers"},{"item":"Year the business started","file":"01 Business"}],
"agents":[{"id":"A3","name":"Instagram","status":"active","last":"2026-12-18","next":"2026-12-25","note":"Weekly posts, week 2"},{"id":"A8","name":"Shikaar","status":"active","last":"2026-12-12","next":"2026-12-27","note":"15-day review"},{"id":"A1","name":"Website","status":"not started","note":"After Module 7"},{"id":"A10","name":"YouTube","status":"not needed","note":"Light mode later"}],
"connections":[{"name":"Google Drive","status":"connected"},{"name":"Google Sheet CRM","status":"connected"},{"name":"Gmail","status":"not connected"},{"name":"Canva","status":"not connected"}],
"activity":[{"date":"2026-12-18","what":"Instagram: week 2 posts approved"},{"date":"2026-12-14","what":"Module 3: ideal customer profile approved, V2"},{"date":"2026-12-12","what":"Shikaar: first leak check done"}]}
</script>
<!-- MDM-DATA-END -->

<script>
{
const D=JSON.parse(document.getElementById('mdm-data').textContent);
const $=i=>document.getElementById(i);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
const d0=new Date();const today=new Date(d0.getFullYear(),d0.getMonth(),d0.getDate());
const pd=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})/.exec(s||'');return m?new Date(+m[1],m[2]-1,+m[3]):null};
const fd=s=>{const d=pd(s);return d?d.toLocaleDateString('en-IN',{day:'numeric',month:'short'}):esc(s)};
$('biz').textContent=D.business||'Your business';
$('sub').textContent='MDM roadmap · updated '+(D.updated||'');
const n=D.now||{};
$('now').innerHTML=[['Now',n.stage],['Next step',n.next_step],['Next sitting',n.next_sitting]].filter(x=>x[1]).map(x=>`<b>${x[0]}</b><span>${esc(x[1])}</span>`).join('');
const R=D.roadmap||[];const cls={'done':'done','in progress':'cur','skipped':'skip','not needed':'skip'};
$('track').style.setProperty('--n',R.length||1);
$('track').innerHTML=R.map(r=>`<div class="st ${cls[r.status]||''}"><div class="dot">${r.status==='done'?'✓':esc(r.id)}</div><p>${esc(r.label)}</p><small>${r.status==='done'&&r.date?fd(r.date):esc(r.status==='in progress'?'now':r.status)}</small></div>`).join('');
const T=(D.todos||[]).filter(t=>t.status!=='done'&&t.status!=='dropped');
const A0=D.agents||[];const late=T.filter(t=>{const d=pd(t.due);return d&&d<today}).length+A0.filter(a=>a.status==='active'&&pd(a.next)&&pd(a.next)<today).length;
T.sort((a,b)=>(pd(a.due)||new Date(9e15))-(pd(b.due)||new Date(9e15)));
const doneM=R.filter(r=>r.status==='done').length;
const A=D.agents||[];
$('figs').innerHTML=[[`${doneM}/${R.length}`,'roadmap steps done',0],[A.filter(a=>a.status==='active').length,'agents working',0],[T.length,'open to-dos',0],[late,'overdue',late>0],[D.decisions_open??0,'faisle waiting',(D.decisions_open||0)>0],[D.missing_total??(D.missing||[]).length,'missing facts',0]].map(f=>`<div class="fig${f[2]?' hot':''}"><strong>${esc(f[0])}</strong><span>${f[1]}</span></div>`).join('');
$('todos').innerHTML=T.length?T.map(t=>{const d=pd(t.due);const l=d&&d<today;return `<li><i class="box"></i><span>${esc(t.task)}</span><span class="due${l?' late':''}">${t.due?(l?'overdue · ':'')+fd(t.due):''}</span><span class="meta">${esc(t.who)}${t.from?' · from '+esc(t.from):''}</span></li>`}).join(''):'<li class="empty">Nothing open. Ask the CEO what is next.</li>';
const M=D.missing||[];
$('miss').innerHTML=M.length?M.map(m=>`<li>${esc(m.item)}<span>${esc(m.file)}</span></li>`).join(''):'<li class="empty">Nothing missing.</li>';
const mt=D.missing_total??M.length;$('missMore').textContent=mt>M.length?`${mt-M.length} more in missing-info.md`:'';
$('agents').innerHTML=A.length?A.map(a=>`<div class="ag"><span class="id">${esc(a.id)}</span><h3>${esc(a.name)}</h3><span class="pill ${a.status==='active'?'active':a.status==='paused'?'paused':''}">${esc(a.status)}</span>${a.last?`<p>Last sitting <b>${fd(a.last)}</b></p>`:''}${a.next?`<p>Next <b class="${pd(a.next)&&pd(a.next)<today?'late':''}">${fd(a.next)}</b></p>`:''}${a.note?`<p>${esc(a.note)}</p>`:''}</div>`).join(''):'<p class="empty">No agents yet.</p>';
const L=D.activity||[];
$('log').innerHTML=L.length?L.map(x=>`<li><time>${fd(x.date)}</time><span>${esc(x.what)}</span></li>`).join(''):'<li class="empty">No activity yet.</li>';
const C=D.connections||[];
$('conn').innerHTML=C.length?C.map(c=>`<li class="${c.status==='connected'?'on':''}">${esc(c.name)} · ${esc(c.status)}</li>`).join(''):'<li>None yet</li>';
{const c=document.querySelector('.st.cur');if(c){const s=c.closest('.scroll');s.scrollLeft=c.offsetLeft-s.clientWidth/2+c.offsetWidth/2}}
$('foot').textContent=(D.sample?'Sample data. ':'')+'Made by the MDM CEO from your Business HQ folder. To change anything, tell the CEO in Claude Code.';
addEventListener('claude:export',e=>e.detail.setRows('#todos',T.map(t=>({'To-do':t.task,'Who':t.who,'Due':t.due,'From':t.from}))));
}
</script>
</body>
</html>

````
