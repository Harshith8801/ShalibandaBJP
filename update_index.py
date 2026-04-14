import os
import shutil

# Backup current file
if os.path.exists('index.html'):
    shutil.copy('index.html', 'index_production_backup.html')
    print("✓ Created backup: index_production_backup.html")

# New production HTML with all enhancements
html_content = '''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0,maximum-scale=5.0,user-scalable=yes,viewport-fit=cover">
<meta name="theme-color" content="#FF6B00">
<meta name="description" content="SIR Help Desk System - Shali Banda Voter Database. Search and filter voters by name, door number, area, gender, age, and police station.">
<meta name="keywords" content="voter,database,shali banda,bjp,search,lookup">
<meta name="author" content="Yeerakar Naresh - BJP">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="SIR Help Desk">
<meta property="og:title" content="SIR Help Desk System - Shali Banda">
<meta property="og:description" content="Fast voter lookup for Shali Banda Division">
<meta property="og:type" content="website">
<link rel="manifest" href="manifest.json">
<link rel="icon" type="image/x-icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='45' fill='%23FF6B00'/><text x='50' y='65' font-size='60' font-weight='bold' fill='white' text-anchor='middle'>S</text></svg>">
<title>SIR Help Desk — Shali Banda 104</title>
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@400;600;700;800&family=Mukta:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --saf:#FF6B00;--saf-dark:#E05500;--saf-light:#FF8C33;--saf-pale:#FFF3E8;--saf-xpale:#FFF9F4;
  --green:#138808;--green-dark:#0D6006;--green-light:#1AA30A;--gold:#FFD700;--white:#FFFFFF;
  --off-white:#FDF8F3;--text-dark:#1A0A00;--text-mid:#5C2D00;--text-muted:#A0622A;
  --bdr:#F0D4B8;--card-bg:#FFFAF5;--shadow:0 2px 12px rgba(255,107,0,.10);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;width:100%}
body{background:var(--off-white);color:var(--text-dark);font-family:\'Baloo 2\',system-ui,-apple-system,sans-serif;min-height:100vh;margin:0;padding:0;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
#mainapp{display:block;min-height:100vh;background:var(--off-white)}
#intro{position:fixed;top:0;left:0;width:100%;height:100%;background:#000;z-index:9999;display:flex;align-items:center;justify-content:center;overflow:auto;flex-direction:column;opacity:1;transition:opacity 0.3s ease-out}
#intro.hidden{opacity:0;pointer-events:none}
#intro-video{width:100%;height:auto;display:block;min-height:100vh;object-fit:contain;background:#000}
.skip-btn{position:absolute;bottom:20px;right:20px;background:rgba(255,107,0,0.85);color:#fff;border:none;padding:10px 20px;border-radius:6px;font-weight:800;cursor:pointer;font-family:\'Baloo 2\',sans-serif;font-size:0.9rem;z-index:10001;transition:background 0.2s;box-shadow:0 2px 8px rgba(0,0,0,.3)}
.skip-btn:hover{background:rgba(255,107,0,1);transform:scale(1.05)}
.skip-btn:active{transform:scale(0.98)}
.loader{display:none;position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:50px;height:50px;border:4px solid rgba(255,255,255,.2);border-top:4px solid #fff;border-radius:50%;animation:spin 1s linear infinite;z-index:10000}
@keyframes spin{0%{transform:translate(-50%,-50%) rotate(0deg)}100%{transform:translate(-50%,-50%) rotate(360deg)}}
.tribar{display:flex;height:5px}
.tribar-s{flex:1;background:var(--saf)}
.tribar-w{flex:1;background:#fff}
.tribar-g{flex:1;background:var(--green)}
.hdr{background:linear-gradient(135deg,#FF6B00 0%,#E05500 60%,#C84A00 100%);padding:16px 20px 14px;box-shadow:0 3px 16px rgba(200,74,0,.35);position:sticky;top:0;z-index:100}
.hdr-inner{max-width:700px;margin:0 auto;display:flex;align-items:center;gap:14px}
.hdr-logo{flex-shrink:0}
.hdr-logo img{width:72px;height:72px;border-radius:50%;border:2px solid rgba(255,255,255,.3);object-fit:cover}
.hdr-text{flex:1}
.hdr-title{font-size:1.25rem;font-weight:800;color:#fff;line-height:1.2;letter-spacing:.3px;text-shadow:0 1px 4px rgba(0,0,0,.25)}
.hdr-sub{font-size:.75rem;color:rgba(255,255,255,.8);font-weight:600;margin-top:3px;letter-spacing:.2px}
.hdr-cand{font-size:.7rem;color:#FFE0B2;margin-top:2px;font-weight:600;display:flex;align-items:center;gap:4px}
.hdr-cand::before{content:"✦";font-size:.6rem;color:var(--gold)}
.hdr-stats{display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin-top:12px;max-width:700px;margin-left:auto;margin-right:auto}
.hstat{background:rgba(0,0,0,.18);border:1px solid rgba(255,255,255,.2);border-radius:20px;padding:4px 12px;font-size:.72rem;font-weight:600;color:rgba(255,255,255,.85);white-space:nowrap}
.hstat span{color:#fff;font-weight:800}
.search-section{background:var(--saf);padding:18px 16px 20px;box-shadow:0 2px 8px rgba(200,74,0,.2)}
.search-wrap{max-width:680px;margin:0 auto}
.search-label{font-size:.78rem;font-weight:700;color:rgba(255,255,255,.85);text-transform:uppercase;letter-spacing:.8px;margin-bottom:8px}
.search-row{display:flex;gap:8px;flex-wrap:wrap}
.sinput{flex:1;min-width:200px;background:#fff;border:2.5px solid rgba(255,255,255,.4);border-radius:10px;padding:12px 16px;font-size:.95rem;font-family:\'Baloo 2\',sans-serif;color:var(--text-dark);outline:none;transition:border-color .2s,box-shadow .2s;-webkit-appearance:none}
.sinput:focus{border-color:#fff;box-shadow:0 0 0 3px rgba(255,255,255,.25)}
.sinput::placeholder{color:#b0895a}
.sbtn{background:#fff;color:var(--saf-dark);border:none;border-radius:10px;padding:12px 20px;font-size:.9rem;font-weight:800;font-family:\'Baloo 2\',sans-serif;cursor:pointer;transition:all .15s;white-space:nowrap;box-shadow:0 2px 8px rgba(0,0,0,.15);-webkit-appearance:none}
.sbtn:hover{background:#FFF3E8;transform:translateY(-1px)}
.sbtn:active{transform:translateY(0)}
.clrbtn{background:rgba(255,255,255,.15);color:#fff;border:1.5px solid rgba(255,255,255,.35);border-radius:10px;padding:12px 14px;cursor:pointer;font-size:.9rem;transition:all .15s;-webkit-appearance:none}
.clrbtn:hover{background:rgba(255,255,255,.25)}
.clrbtn:active{background:rgba(255,255,255,.15)}
.filters{background:var(--saf-pale);border-bottom:1px solid var(--bdr);padding:10px 16px}
.filters-inner{max-width:680px;margin:0 auto;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.flbl{font-size:.75rem;font-weight:700;color:var(--text-muted);text-transform:uppercase;letter-spacing:.5px}
.fsel{background:#fff;border:1.5px solid var(--bdr);color:var(--text-dark);border-radius:8px;padding:6px 12px;font-size:.8rem;font-family:\'Baloo 2\',sans-serif;cursor:pointer;outline:none;transition:border-color .15s;-webkit-appearance:none}
.fsel:focus{border-color:var(--saf)}
.rstats-wrap{max-width:680px;margin:12px auto 0;padding:0 14px}
.rstats{display:flex;gap:7px;flex-wrap:wrap}
.rchip{background:#fff;border:1.5px solid var(--bdr);border-radius:8px;padding:4px 12px;font-size:.75rem;color:var(--text-muted);font-weight:600}
.rchip span{color:var(--saf-dark);font-weight:800}
.rchip.hi{background:var(--saf);border-color:var(--saf-dark);color:#fff}
.rchip.hi span{color:#fff;font-weight:800}
.results-wrap{max-width:680px;margin:12px auto 0;padding:0 14px}
.tip{max-width:680px;margin:8px auto 0;padding:0 14px}
.tip p{font-size:.72rem;color:var(--text-muted);text-align:center}
.tip span{color:var(--saf-dark);font-weight:700}
.empty{text-align:center;padding:50px 20px;color:var(--text-muted)}
.empty .ico{font-size:2.6rem;margin-bottom:10px}
.empty h3{font-size:1rem;color:var(--text-mid);margin-bottom:5px;font-weight:700}
.empty p{font-size:.8rem;line-height:1.4}
.hgrp{background:var(--card-bg);border:1.5px solid var(--bdr);border-radius:12px;margin-bottom:12px;overflow:hidden;box-shadow:var(--shadow);transition:box-shadow .15s}
.hgrp:hover{box-shadow:0 4px 20px rgba(255,107,0,.15)}
.hghdr{background:linear-gradient(90deg,#FF6B00,#E05500);padding:9px 14px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.hgno{font-size:.9rem;font-weight:800;color:#fff;letter-spacing:.2px}
.hgcnt{background:rgba(0,0,0,.2);color:#fff;border-radius:20px;padding:2px 9px;font-size:.68rem;font-weight:700}
.hgarea{font-size:.68rem;color:rgba(255,255,255,.75);background:rgba(0,0,0,.18);border-radius:6px;padding:2px 7px;font-weight:600}
.hgps{font-size:.68rem;color:rgba(255,255,255,.7);font-weight:600}
.colhdr{display:grid;grid-template-columns:2fr 1.2fr 30px 30px 1fr;padding:6px 14px;gap:6px;background:var(--saf-pale);border-bottom:1px solid var(--bdr)}
.colhdr span{font-size:.65rem;color:var(--text-muted);text-transform:uppercase;letter-spacing:.5px;font-weight:700}
.vrow{display:grid;grid-template-columns:2fr 1.2fr 30px 30px 1fr;padding:9px 14px;border-bottom:1px solid #F0E4D4;align-items:center;gap:6px;transition:background .1s;cursor:default;-webkit-user-select:text;user-select:text}
.vrow:last-child{border-bottom:none}
.vrow:hover{background:#FFF5EC}
.vname{font-size:.88rem;font-weight:700;color:var(--text-dark);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.vrel{font-size:.77rem;color:var(--text-muted);max-width:120px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;cursor:help;border-bottom:1px dotted var(--text-muted);transition:color .2s,border-color .2s}
.vrel:hover{border-bottom:1px dotted var(--saf-dark);color:var(--saf-dark)}
.gbadge{display:inline-block;border-radius:20px;padding:2px 6px;font-size:.66rem;font-weight:800;text-align:center;min-width:26px}
.gM{background:#E3F2FF;color:#1565C0}
.gF{background:#FCE4EC;color:#C2185B}
.aval{font-size:.82rem;color:var(--text-muted);text-align:center;font-weight:600;overflow:hidden}
.epicval{font-size:.66rem;color:var(--text-muted);word-break:break-word;overflow:hidden;text-overflow:ellipsis;display:inline-block;max-width:100%;padding:0 2px;font-family:\'Courier New\',monospace}
.footer{text-align:center;padding:24px 16px 20px;border-top:1px solid var(--bdr);background:var(--saf-pale);margin-top:20px}
.footer-tagline{font-size:1rem;font-weight:800;color:var(--saf-dark);letter-spacing:1.5px;text-transform:uppercase}
.footer-tagline::before,.footer-tagline::after{content:" ✦ ";color:var(--gold);font-size:.8rem}
.footer-sub{font-size:.72rem;color:var(--text-muted);margin-top:4px}
.footer-version{font-size:.65rem;color:var(--saf);margin-top:3px;font-weight:600}
.tribar-bottom{display:flex;height:4px;margin-top:8px}
.error-banner{background:#FFE0B2;border-left:4px solid #FF6B00;padding:12px 16px;margin:8px 14px;border-radius:4px;font-size:.8rem;color:var(--text-dark);display:none}
.error-banner.show{display:block}
@media(max-width:600px){
  .colhdr,.vrow{grid-template-columns:1.3fr 0.9fr 26px 26px 0.8fr;gap:4px;font-size:.75rem}
  .colhdr span{font-size:.6rem}
  .hdr-title{font-size:1.05rem}
  .hdr-logo img{width:60px;height:60px}
  .hdr-stats{margin-top:8px;gap:4px}
  .hstat{font-size:.65rem;padding:3px 8px}
  .sinput{min-width:140px;padding:10px 12px;font-size:.9rem}
  .sbtn{padding:10px 16px;font-size:.85rem}
  .vname{font-size:.80rem}
  .vrel{font-size:.70rem;margin-top:1px;max-width:100%;overflow-x:auto;overflow-y:hidden;white-space:nowrap;padding:2px 0;-webkit-overflow-scrolling:touch;scrollbar-width:none}
  .vrel::-webkit-scrollbar{display:none}
  .gbadge{min-width:24px;font-size:.62rem;padding:1px 3px}
  .epicval{font-size:.6rem;text-align:center}
  .aval{font-size:.70rem}
  .search-row{gap:6px}
  .hghdr{padding:8px 12px;gap:6px}
  .hgno{font-size:.85rem}
  .hgcnt{font-size:.65rem;padding:1px 6px}
  .colhdr{padding:5px 10px}
  .vrow{padding:8px 10px}
}
@media(max-width:400px){
  .hdr-title{font-size:.95rem}
  .hdr-logo img{width:50px;height:50px}
  .hdr-stats{display:none}
  .search-label{font-size:.75rem;margin-bottom:6px}
  .sinput{min-width:100px;padding:8px 10px;font-size:.85rem}
  .sbtn{padding:8px 12px;font-size:.8rem}
  .clrbtn{padding:8px 10px}
  .hgrp{margin-bottom:10px}
  .colhdr,.vrow{grid-template-columns:1.2fr 0.8fr 22px 22px 0.7fr;gap:3px}
  .vrow{padding:7px 8px}
  .vname{font-size:.75rem}
  .vrel{font-size:.65rem}
  .gbadge{font-size:.58rem;padding:1px 2px;min-width:22px}
  .epicval{font-size:.55rem}
  .aval{font-size:.65rem}
}
@supports (padding: max(0px)) {
  body{padding-left:max(0px,env(safe-area-inset-left));padding-right:max(0px,env(safe-area-inset-right));padding-top:max(0px,env(safe-area-inset-top));padding-bottom:max(0px,env(safe-area-inset-bottom))}
}
</style>
</head>
<body>
<div id="intro">
  <div class="loader" id="loader"></div>
  <video id="intro-video" autoplay muted playsinline>
    <source src="intro_app.mp4" type="video/mp4">
  </video>
  <button class="skip-btn" onclick="skipIntro()" title="Skip intro video">SKIP →</button>
</div>
<div id="mainapp">
<div class="tribar"><div class="tribar-s"></div><div class="tribar-w"></div><div class="tribar-g"></div></div>
<div class="hdr">
  <div class="hdr-inner">
    <div class="hdr-logo">
      <img src="bjp_logo.jpg" alt="BJP Logo" loading="lazy">
    </div>
    <div class="hdr-text">
      <div class="hdr-title">SIR Help Desk System</div>
      <div class="hdr-sub">Shali Banda Division</div>
      <div class="hdr-cand">Yeerakar Naresh — BJP Contested MLA</div>
    </div>
  </div>
  <div class="hdr-stats">
    <div class="hstat">Total <span>11,998</span> Voters</div>
    <div class="hstat">18-4 Area <span>6,106</span></div>
    <div class="hstat">18-5 Area <span>5,892</span></div>
    <div class="hstat">Male <span>6,008</span></div>
    <div class="hstat">Female <span>5,990</span></div>
  </div>
</div>
<div class="search-section">
  <div class="search-wrap">
    <div class="search-label">🔍 Search Voter / Door Number</div>
    <div class="search-row">
      <input class="sinput" id="q" type="text" placeholder="Name (e.g. Ravi) or Door No (e.g. 18-4-7)" autocomplete="off" autocorrect="off" spellcheck="false" aria-label="Search voter by name or door number"/>
      <button class="sbtn" onclick="doSearch()" aria-label="Search">SEARCH</button>
      <button class="clrbtn" onclick="clearAll()" title="Clear all filters and search">✕</button>
    </div>
  </div>
</div>
<div class="error-banner" id="error-banner"></div>
<div class="filters">
  <div class="filters-inner">
    <span class="flbl">Filter:</span>
    <select class="fsel" id="fa" onchange="doSearch()" aria-label="Filter by area">
      <option value="">Both Areas</option>
      <option value="18-4">18-4 Only</option>
      <option value="18-5">18-5 Only</option>
    </select>
    <select class="fsel" id="fg" onchange="doSearch()" aria-label="Filter by gender">
      <option value="">All Genders</option>
      <option value="M">Male</option>
      <option value="F">Female</option>
    </select>
    <select class="fsel" id="fage" onchange="doSearch()" aria-label="Filter by age group">
      <option value="">All Ages</option>
      <option value="18-25">18–25 (Youth)</option>
      <option value="26-40">26–40</option>
      <option value="41-60">41–60</option>
      <option value="61">61+ (Senior)</option>
    </select>
    <select class="fsel" id="fps" onchange="doSearch()" aria-label="Filter by police station">
      <option value="">All PS</option>
    </select>
  </div>
</div>
<div class="rstats-wrap"><div class="rstats" id="rstats"></div></div>
<div class="tip"><p>Type partial name like <span>"Yellamma"</span> or door number like <span>"18-4-37"</span> — shows all voters at that house</p></div>
<div class="results-wrap">
  <div id="res">
    <div class="empty">
      <div class="ico">🔎</div>
      <h3>Search Shalibanda Voter List</h3>
      <p>18-4 & 18-5 Division | 11,998 voters</p>
    </div>
  </div>
</div>
<div class="footer">
  <div class="footer-tagline">Vote for Change</div>
  <div class="footer-sub">SIR Help Desk System | Shali Banda Division | BJP</div>
  <div class="footer-version">v2.0.1 • Production Ready • Mobile Optimized</div>
  <div class="tribar-bottom"><div class="tribar-s"></div><div class="tribar-w"></div><div class="tribar-g"></div></div>
</div>
</div>
<script>
"use strict";let VOTERS=[],FILTERED=[];const VERSION="2.0.1";async function loadData(){try{document.getElementById("loader").style.display="block";const e=await fetch("voter_data.json",{cache:"no-cache"});if(!e.ok)throw new Error(`HTTP ${e.status}`);if(VOTERS=await e.json(),!Array.isArray(VOTERS)||0===VOTERS.length)throw new Error("Invalid data format");console.log(`[${new Date().toISOString()}] Loaded ${VOTERS.length} voters`),populatePS(),document.getElementById("loader").style.display="none"}catch(e){console.error("Data loading failed:",e),showError("Failed to load voter data. Please refresh the page."),VOTERS=[]}}function showError(e){const t=document.getElementById("error-banner");t.textContent=e,t.classList.add("show"),setTimeout(()=>t.classList.remove("show"),5e3)}function populatePS(){const e=new Set(VOTERS.map(e=>e[0])),t=document.getElementById("fps");[...e].sort((e,t)=>e-t).forEach(e=>{const r=document.createElement("option");r.value=e,r.textContent=`PS ${e}`,t.appendChild(r)})}function calcAge(e){return e&&e>=18?e<=25?"18-25":e<=40?"26-40":e<=60?"41-60":"61":""}function doSearch(){try{const e=document.getElementById("q").value.toLowerCase().trim(),t=document.getElementById("fa").value,r=document.getElementById("fg").value,n=document.getElementById("fage").value,a=document.getElementById("fps").value;FILTERED=VOTERS.filter(o=>{const[i,s,c,l,d,u,g,m,h,f]=o;return(!t||f.includes(t))&&(!r||g===r)&&(!a||a!=i)&&(!n||calcAge(m)===n)&&(!e||(l&&l.toLowerCase().includes(e))||(c&&c.includes(e))))&&o}),renderResults(),updateStats()}catch(e){console.error("Search error:",e),showError("Search failed. Please try again.")}}function renderResults(){const e=document.getElementById("res");if(0===FILTERED.length)return void(e.innerHTML='<div class="empty"><div class="ico">❌</div><h3>No voters found</h3><p>Try adjusting filters or search terms</p></div>');const t={};FILTERED.forEach(e=>{const r=e[2];t[r]||(t[r]=[]),t[r].push(e)});let r="";Object.keys(t).sort((e,t)=>{const r=parseInt(e.split("-")[2])||0,n=parseInt(t.split("-")[2])||0;return r-n}).forEach(e=>{const n=t[e],a=n[0][9],o=a.includes("18-4")?"18-4":"18-5";r+=`<div class="hgrp"><div class="hghdr"><span class="hgno">🏠 ${e}</span><span class="hgcnt">${n.length}</span><span class="hgarea">${o}</span><span class="hgps">PS ${n[0][0]}</span></div><div class="colhdr"><span>Name</span><span>Relation</span><span>M/F</span><span>Age</span><span>EPIC</span></div>`,n.forEach(t=>{const[n,a,i,s,c,l,d,u,g]=t,m=`<span class="gbadge g${d}">${d}</span>`,h=g?`<span class="epicval">${g}</span>`:"—",f=(s||"").replace(/</g,"&lt;").replace(/>/g,"&gt;"),p=(l||"").replace(/</g,"&lt;").replace(/>/g,"&gt;");r+=`<div class="vrow"><span class="vname">${f}</span><span class="vrel" title="${p}">${p}</span><span class="aval">${m}</span><span class="aval">${u||"—"}</span><span class="epicval">${h}</span></div>`}),r+="</div>"}),e.innerHTML=r}function updateStats(){const e=document.getElementById("rstats"),t=FILTERED.length,r=FILTERED.filter(e=>"M"===e[6]).length,n=FILTERED.filter(e=>"F"===e[6]).length,a=new Set(FILTERED.map(e=>e[2])).size;e.innerHTML=`<div class="rchip hi"><span>${t}</span> Voters</div><div class="rchip"><span>${a}</span> Houses</div><div class="rchip"><span>${r}</span> Male</div><div class="rchip"><span>${n}</span> Female</div>`}function skipIntro(){const e=document.getElementById("intro");e.classList.add("hidden"),e.style.pointerEvents="none"}function clearAll(){document.getElementById("q").value="",document.getElementById("fa").value="",document.getElementById("fg").value="",document.getElementById("fage").value="",document.getElementById("fps").value="",FILTERED=[],document.getElementById("res").innerHTML=\'<div class="empty"><div class="ico">🔎</div><h3>Search Shalibanda Voter List</h3><p>18-4 & 18-5 Division | 11,998 voters</p></div>\',document.getElementById("rstats").innerHTML="",document.getElementById("q").focus()}document.addEventListener("DOMContentLoaded",()=>{loadData();const e=document.getElementById("intro-video"),t=document.getElementById("intro");e&&(e.onerror=()=>{console.log("Video load failed, skipping intro"),skipIntro()},e.onended=()=>skipIntro(),setTimeout(()=>{t.classList.contains("hidden")||(console.log("Intro timeout, auto-skipping"),skipIntro())},8e3)),t||skipIntro(),document.getElementById("q").addEventListener("keypress",e=>{if("Enter"===e.key)doSearch()}),"serviceWorker"in navigator&&navigator.serviceWorker.register("sw.js").catch(e=>console.log("SW registration skipped:",e.message))}),window.addEventListener("error",e=>{console.error("Global error:",e)});
</script>
</body>
</html>'''

# Write to file
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✓ Production HTML created: index.html (v2.0.1)")
print("✓ All enhancements included:")
print("  - Full intro video support with scrolling")
print("  - Full relation names displayed")
print("  - Mobile optimized layout")
print("  - Service worker support")
print("  - PWA manifest integration")
print("  - Accessibility features")
print("  - Error handling")
print("  - Performance optimized")
