#!/usr/bin/env python3
"""HireVaala static site generator. Edit data/jobs.json, run: python3 build.py"""
import json, os, html, datetime, shutil
BASE="https://hirevaala.in"; ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,"site")
jobs=json.load(open(os.path.join(ROOT,"data/jobs.json")))
WA_CHANNELS={
 "walkin":("Daily Walkin Channel","https://whatsapp.com/channel/0029Vb9sMRt2v1IyHgTeAh0k","Roz ke walk-in interview alerts — Hyderabad, Bangalore, Gurgaon."),
 "private":("Private Job Latest Alert","https://whatsapp.com/channel/0029VbDxDHtId7nR7NBCBE0c","Daily private and fresher job alerts."),
 "govt":("Government Latest Job Alert","https://whatsapp.com/channel/0029Vb9Dg3h4Y9lpLVAL3j43","Daily government job alerts — SSC, Railway, Bank, State jobs."),
}
TG_CHANNELS={
 "walkin":("Daily Walkin Job","https://t.me/Daily_walkin_job"),
 "private":("Fresher Job Alert","https://t.me/Fresher_Job_Alert"),
 "govt":("Government Latest Job Alert","https://t.me/Government_latest_job_alaert"),
}
WA_ICON='<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.2-4.7-4.1-4.9-4.3-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.5 2.6 1.6.3.1.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.1 1c.3.2.5.3.6.4 0 .1 0 .7-.2 1.3z"/></svg>'
TG_ICON='<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M21.9 4.6 19 19.3c-.2 1-.8 1.2-1.7.8l-4.6-3.4-2.2 2.1c-.3.3-.5.5-1 .5l.4-4.7L18 6.9c.4-.3-.1-.5-.6-.2L6.9 13.3 2.4 11.9c-1-.3-1-1 .2-1.4l17.6-6.8c.8-.3 1.5.2 1.7.9z"/></svg>'
CAT_META={
 "walkin":("🚶","Daily Walkin","Walk-in interview alerts — Hyderabad, Bangalore, Gurgaon"),
 "private":("💼","Private / Fresher Jobs","Daily private company and fresher job alerts"),
 "govt":("🏛️","Government Jobs","SSC, Railway, Bank and State government job alerts"),
}
WA_CSS="""
.alertbox{background:#fff;border:1px solid #e2e8f0;border-radius:20px;padding:18px 16px;margin:20px 0;box-shadow:0 10px 30px rgba(11,42,91,.08);text-align:center}
.alertbox h2{margin:0;font-size:19px;color:#0b2a5b}
.alertbox p{margin:5px 0 0;color:#475569;font-size:14px}
.alertbox .hindi{color:#94a3b8}
.alertbtns{display:flex;gap:10px;margin-top:14px}
.alertbtn{flex:1;display:flex;align-items:center;justify-content:center;gap:8px;border:0;cursor:pointer;padding:14px 10px;border-radius:14px;font-size:16px;font-weight:800;color:#fff;font-family:inherit;transition:transform .15s,box-shadow .15s}
.alertbtn small{display:block;font-size:11px;font-weight:600;opacity:.85}
.alertbtn:active{transform:scale(.97)}
.alertbtn.wa{background:linear-gradient(135deg,#1eb85a,#128c4a);box-shadow:0 8px 18px rgba(18,140,74,.35)}
.alertbtn.tg{background:linear-gradient(135deg,#2aabee,#1b7fb8);box-shadow:0 8px 18px rgba(34,158,217,.35)}
.alertbtn:hover{filter:brightness(1.06)}
.sheetov{display:none;position:fixed;inset:0;background:rgba(7,20,40,.55);z-index:90;backdrop-filter:blur(2px)}
.sheetov.open{display:block}
.sheet{position:fixed;left:0;right:0;bottom:0;z-index:91;background:#fff;border-radius:24px 24px 0 0;padding:10px 18px 26px;transform:translateY(105%);transition:transform .3s cubic-bezier(.32,.72,.35,1);max-width:520px;margin:auto;box-shadow:0 -12px 40px rgba(0,0,0,.25)}
.sheet.open{transform:translateY(0)}
.sheet .grab{width:44px;height:5px;border-radius:99px;background:#cbd5e1;margin:4px auto 14px}
.sheet h3{margin:0 0 2px;font-size:19px;color:#0b2a5b;display:flex;align-items:center;gap:9px}
.sheet .sub{margin:0 0 14px;color:#64748b;font-size:13.5px}
.sheet .x{position:absolute;top:14px;right:16px;border:0;background:#f1f5f9;width:32px;height:32px;border-radius:50%;font-size:15px;cursor:pointer;color:#334155}
.chopt{display:flex;align-items:center;gap:13px;padding:14px;border:1.5px solid #e2e8f0;border-radius:16px;margin:10px 0;color:#14213d!important;background:#fbfdff;transition:border-color .15s,background .15s}
.chopt:hover{border-color:#93c5fd;background:#f0f7ff}
.chopt .ic{width:46px;height:46px;flex:0 0 46px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:22px;background:#eef4ff}
.chopt b{display:block;font-size:16px;color:#0b2a5b}.chopt .tag[hidden]{display:none}
.chopt span{display:block;font-size:13px;color:#64748b;margin-top:1px}
.chopt .arr{margin-left:auto;color:#94a3b8;font-size:20px;font-weight:800}
.chopt.hot{border-color:#f59e0b;background:#fffbeb;box-shadow:0 6px 16px rgba(245,158,11,.18)}
.chopt .tag{display:inline-block;background:#f59e0b;color:#fff;font-size:10.5px;font-weight:800;border-radius:99px;padding:2px 8px;margin-left:7px;vertical-align:2px;letter-spacing:.02em}
.sheet .free{text-align:center;color:#94a3b8;font-size:12.5px;margin:12px 0 0}
@media(min-width:700px){.sheet{bottom:auto;top:50%;border-radius:24px;transform:translateY(-40%) scale(.97);opacity:0;pointer-events:none}.sheet.open{transform:translateY(-50%) scale(1);opacity:1;pointer-events:auto}}
.drawer a.walink{color:#128c4a}.drawer a.tglink{color:#1b7fb8}
footer a.walink{color:#7bf1a8;font-weight:700}footer a.tglink{color:#7dd3fc;font-weight:700}
.chanbtns{display:flex;gap:8px;margin:8px 0}
.chanbtns button{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;border:0;cursor:pointer;padding:11px 6px;border-radius:11px;font-weight:800;font-size:13.5px;color:#fff;font-family:inherit}
.chanbtns .wa{background:linear-gradient(135deg,#1eb85a,#128c4a)}
.chanbtns .tg{background:linear-gradient(135deg,#2aabee,#1b7fb8)}
@media(max-width:699px){header nav{display:none}header .wrap{justify-content:flex-start}.logo{margin:0 auto}}
header{background:linear-gradient(135deg,#081f45,#0b2a5b 60%,#0d3a7a);box-shadow:0 4px 18px rgba(8,31,69,.35)}
"""
def alert_btns(highlight=""):
    return (f'<div class="alertbtns">'
      f'<button type="button" class="alertbtn wa" onclick="openSheet(\'wa\',\'{highlight}\')">{WA_ICON}<span>WhatsApp<small>Free daily alerts</small></span></button>'
      f'<button type="button" class="alertbtn tg" onclick="openSheet(\'tg\',\'{highlight}\')">{TG_ICON}<span>Telegram<small>Free daily alerts</small></span></button></div>')
def wa_box(keys,heading="📲 Get Daily Job Alerts — Free"):
    highlight=keys[0] if len(keys)==1 else ""
    return (f'<section class="alertbox"><h2>{heading}</h2>'
      f'<p>Choose WhatsApp or Telegram, then pick your channel.</p>'
      f'<p class="hindi">Hindi me: WhatsApp ya Telegram chunein, fir apna channel select karein. Join bilkul free hai.</p>'
      f'{alert_btns(highlight)}</section>')
def sheet_html():
    def opts(channels):
        out=""
        for key in ("walkin","private","govt"):
            name,url=channels[key][0],channels[key][1]
            icon,title,desc=CAT_META[key]
            out+=f'<a class="chopt" data-cat="{key}" href="{url}" target="_blank" rel="noopener"><span class="ic">{icon}</span><span><b>{title}<span class="tag" hidden>★ Best for this page</span></b><span>{desc}</span></span><span class="arr">›</span></a>'
        return out
    return f"""
<div class="sheetov" id="sheetov" onclick="closeSheet()"></div>
<div class="sheet" id="sheet-wa" role="dialog" aria-modal="true" aria-label="WhatsApp channels"><div class="grab"></div><button class="x" onclick="closeSheet()" aria-label="Close">✕</button>
<h3><span style="color:#128c4a;display:inline-flex">{WA_ICON}</span> WhatsApp Channels</h3><p class="sub">Which job alerts do you want? Tap one to join free.</p>{opts(WA_CHANNELS)}
<p class="free">100% free · No spam · Leave anytime</p></div>
<div class="sheet" id="sheet-tg" role="dialog" aria-modal="true" aria-label="Telegram channels"><div class="grab"></div><button class="x" onclick="closeSheet()" aria-label="Close">✕</button>
<h3><span style="color:#1b7fb8;display:inline-flex">{TG_ICON}</span> Telegram Channels</h3><p class="sub">Which job alerts do you want? Tap one to join free.</p>{opts(TG_CHANNELS)}
<p class="free">100% free · No spam · Leave anytime</p></div>
<script>
function openSheet(p,hot){{closeSheet();var sh=document.getElementById('sheet-'+p);sh.querySelectorAll('.chopt').forEach(function(o){{var on=o.dataset.cat===hot;o.classList.toggle('hot',on);o.querySelector('.tag').hidden=!on}});document.getElementById('sheetov').classList.add('open');sh.classList.add('open');document.body.style.overflow='hidden'}}
function closeSheet(){{document.getElementById('sheetov').classList.remove('open');document.querySelectorAll('.sheet').forEach(function(s){{s.classList.remove('open')}});document.body.style.overflow=''}}
document.addEventListener('keydown',function(e){{if(e.key==='Escape')closeSheet()}});
</script>"""
def job_channel(j):
    if "walkin" in j.get("tags",[]): return "walkin"
    return "govt" if j["type"]=="govt" else "private"
def hub_channels(slug):
    if "walkin" in slug: return ["walkin"]
    if slug in ("private-jobs","it-jobs","bank-jobs","company-jobs","work-from-home-jobs","2024-batch-jobs","2025-batch-jobs","2026-batch-jobs"): return ["private"]
    if slug in ("govt-jobs","state-jobs","admit-card","results","answer-key","syllabus") or slug.endswith("-govt-jobs"): return ["govt"]
    return ["walkin","private","govt"]
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f4f7fb;color:#14213d;line-height:1.55}
a{color:#0b5cad;text-decoration:none}header{background:#0b2a5b;color:#fff;padding:14px 16px;position:sticky;top:0;z-index:9}
header .wrap{max-width:1000px;margin:auto;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.logo{font-size:24px;font-weight:800;color:#fff;display:inline-flex;align-items:center;gap:9px}.logo span{color:#ffb703}.logo img{width:38px;height:38px;border-radius:10px}.sec{margin:28px 0}.sec-head{display:flex;justify-content:space-between;align-items:center}.sec-head a{font-weight:800}nav a{color:#dbeafe;margin-left:14px;font-weight:600}
main{max-width:1000px;margin:auto;padding:18px 14px 90px}.hero{background:linear-gradient(135deg,#0b2a5b,#0b5cad);color:#fff;border-radius:18px;padding:26px 20px}
.hero h1{margin:0 0 8px;font-size:30px;line-height:1.2}.search{width:100%;padding:14px;border:0;border-radius:12px;font-size:16px;margin-top:14px}
.chips{margin:14px 0}.chip{display:inline-block;background:#fff;border:1px solid #cbd5e1;border-radius:999px;padding:7px 13px;margin:3px;font-weight:600}
.card{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:16px;margin:12px 0}
.clogo{width:44px;height:44px;object-fit:contain;border:1px solid #e2e8f0;border-radius:12px;background:#fff;padding:4px;vertical-align:middle;margin-right:10px}.clogo.big{width:64px;height:64px}.cardhead{display:flex;align-items:center;gap:4px}.badge{display:inline-block;background:#e0f2fe;color:#075985;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
.badge.govt{background:#dcfce7;color:#166534}.card h3{margin:8px 0 4px;font-size:19px}.meta{color:#475569;font-size:14px}
.btn{display:inline-block;background:#f97316;color:#fff!important;padding:11px 18px;border-radius:11px;font-weight:800;margin-top:10px}
.btn.alt{background:#fff;color:#0b5cad!important;border:2px solid #0b5cad;margin-right:8px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}.tile{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:16px;text-align:center;font-weight:800}
table{width:100%;border-collapse:collapse;background:#fff}td,th{border:1px solid #e2e8f0;padding:10px;text-align:left}
.warn{background:#fff7ed;border:1px solid #fdba74;border-radius:14px;padding:14px}.wa{background:#128c4a;color:#fff;border-radius:16px;padding:18px;text-align:center}
footer{background:#0b2a5b;color:#dbeafe;padding:24px 16px}footer a{color:#fff;margin-right:14px}
.iconbtn{background:none;border:0;color:#fff;font-size:26px;cursor:pointer;padding:4px 8px}
.drawer{position:fixed;top:0;left:-300px;width:280px;height:100%;background:#fff;z-index:50;transition:left .25s;overflow:auto;padding:18px;box-shadow:2px 0 20px rgba(0,0,0,.2)}
.drawer.open{left:0}.drawer a{display:block;padding:11px 6px;color:#14213d;font-weight:600;border-bottom:1px solid #eef2f7}
.drawer h3{margin:18px 0 4px;color:#0b5cad}.overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:49}.overlay.open{display:block}
.bottomnav{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #e2e8f0;display:flex;z-index:40}
.bottomnav a{flex:1;text-align:center;padding:9px 2px;font-size:12px;font-weight:700;color:#334155}
.footgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px;max-width:1000px;margin:auto}
.footgrid a{display:block;margin:6px 0}.crumb{font-size:14px;color:#64748b}.likepdfbox{background:linear-gradient(135deg,#ecfeff,#dbeafe);border:2px solid #0284c7;border-radius:16px;padding:18px;margin:18px 0;text-align:center;box-shadow:0 8px 22px rgba(2,132,199,.16)}.likepdfbox h3{margin:0 0 6px;color:#075985;font-size:21px}.likepdfbox p{margin:6px 0}.likepdfbtn{display:block;max-width:560px;margin:14px auto 4px;padding:16px 20px;border-radius:14px;background:linear-gradient(135deg,#0284c7,#2563eb);color:#fff!important;font-size:19px;font-weight:900;line-height:1.25;box-shadow:0 8px 18px rgba(37,99,235,.28)}.likepdfbtn:hover,.likepdfbtn:focus{background:linear-gradient(135deg,#0369a1,#1d4ed8);outline:3px solid #7dd3fc;outline-offset:2px}.applybox{background:linear-gradient(135deg,#fff7ed,#ffedd5);border:2px solid #f97316;border-radius:18px;padding:22px 18px;margin:28px 0;text-align:center;scroll-margin-top:90px}.applybox .btn{display:block;max-width:520px;margin:14px auto 6px;padding:16px 20px;font-size:19px;border-radius:14px}.jump{display:inline-block;background:#0b2a5b;color:#fff!important;padding:11px 18px;border-radius:11px;font-weight:800;margin:8px 0}.jobsec{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:18px;margin:16px 0}.jobsec h2{margin-top:0}.jobsec li{margin:7px 0}main{padding-bottom:110px}.hindi{font-size:13px;color:#64748b;margin-top:4px}.hero .hindi{color:#dbeafe}footer .hindi{color:#bfdbfe}
@media(min-width:700px){.bottomnav{display:none}}
.sticky{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #e2e8f0;padding:10px;display:flex;gap:10px;justify-content:center}
.sticky a{flex:1;max-width:300px;text-align:center}@media(min-width:700px){.iconbtn{background:none;border:0;color:#fff;font-size:26px;cursor:pointer;padding:4px 8px}
.drawer{position:fixed;top:0;left:-300px;width:280px;height:100%;background:#fff;z-index:50;transition:left .25s;overflow:auto;padding:18px;box-shadow:2px 0 20px rgba(0,0,0,.2)}
.drawer.open{left:0}.drawer a{display:block;padding:11px 6px;color:#14213d;font-weight:600;border-bottom:1px solid #eef2f7}
.drawer h3{margin:18px 0 4px;color:#0b5cad}.overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:49}.overlay.open{display:block}
.bottomnav{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #e2e8f0;display:flex;z-index:40}
.bottomnav a{flex:1;text-align:center;padding:9px 2px;font-size:12px;font-weight:700;color:#334155}
.footgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px;max-width:1000px;margin:auto}
.footgrid a{display:block;margin:6px 0}.crumb{font-size:14px;color:#64748b}.hindi{font-size:13px;color:#64748b;margin-top:4px}.hero .hindi{color:#dbeafe}footer .hindi{color:#bfdbfe}
@media(min-width:700px){.bottomnav{display:none}}
.sticky{display:none}main{padding-bottom:40px}}"""
def page(title,desc,body,path,schema=""):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="google-site-verification" content="uui5YpUC_J7i1Gl1V8JhXxwPZBMK6125C6i8vE7b0vc" />
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website"><link rel="icon" href="/logo.svg" type="image/svg+xml">
<style>{CSS}{WA_CSS}</style>{schema}</head><body>
<header><div class="wrap"><button class="iconbtn" aria-label="Menu" onclick="toggleMenu()">☰</button><a class="logo" href="/"><img src="/logo.svg" alt="HireVaala logo">Hire<span>Vaala</span></a><nav><a href="/">Home</a><a href="/private-jobs/">Private</a><a href="/govt-jobs/">Govt</a><a href="/fresher-jobs/">Freshers</a><a href="/state-jobs/">State Jobs</a><a href="/hyderabad-jobs/">Hyderabad</a><a href="/walkin-jobs/">Walkin</a><a href="/about/">About</a></nav></div></header>
<div class="overlay" id="ov" onclick="toggleMenu()"></div>
<aside class="drawer" id="drawer"><button class="iconbtn" style="color:#14213d;float:right" onclick="toggleMenu()">✕</button><a class="logo" style="color:#0b2a5b" href="/"><img src="/logo.svg" alt="HireVaala logo">Hire<span>Vaala</span></a>
<h3>Jobs</h3><a href="/">🏠 Home</a><a href="/private-jobs/">Private Jobs</a><a href="/govt-jobs/">Government Jobs</a><a href="/fresher-jobs/">Fresher Jobs</a><a href="/hyderabad-jobs/">Hyderabad Jobs</a><a href="/walkin-jobs/">Walkin Jobs</a><a href="/hyderabad-walkin-jobs/">🚶 Hyderabad Walkin</a><a href="/bangalore-walkin-jobs/">🚶 Bangalore Walkin</a><a href="/gurgaon-walkin-jobs/">🚶 Gurgaon Walkin</a><a href="/work-from-home-jobs/">Work From Home</a>
<h3>State Jobs</h3><a href="/state-jobs/">All State Jobs</a><a href="/telangana-govt-jobs/">Telangana</a><a href="/andhra-pradesh-govt-jobs/">Andhra Pradesh</a><a href="/up-govt-jobs/">Uttar Pradesh</a><a href="/bihar-govt-jobs/">Bihar</a><a href="/mp-govt-jobs/">Madhya Pradesh</a><a href="/rajasthan-govt-jobs/">Rajasthan</a>
<h3>Private Sections</h3><a href="/it-jobs/">IT Jobs</a><a href="/bank-jobs/">Bank Jobs</a><a href="/company-jobs/">Company-wise Jobs</a><a href="/2024-batch-jobs/">2024 Batch</a><a href="/2025-batch-jobs/">2025 Batch</a>
<h3>Qualification</h3><a href="/10th-pass-jobs/">10th Pass</a><a href="/12th-pass-jobs/">12th Pass</a><a href="/iti-jobs/">ITI</a><a href="/diploma-jobs/">Diploma</a><a href="/graduate-jobs/">Graduate</a><a href="/btech-jobs/">B.Tech</a><a href="/2026-batch-jobs/">2026 Batch</a>
<h3>Exam</h3><a href="/admit-card/">Admit Card</a><a href="/results/">Results</a><a href="/answer-key/">Answer Key</a><a href="/syllabus/">Syllabus</a>
<h3>Daily Job Alerts — Free</h3><div class="chanbtns"><button type="button" class="wa" onclick="toggleMenu();openSheet('wa','')">WhatsApp</button><button type="button" class="tg" onclick="toggleMenu();openSheet('tg','')">Telegram</button></div>
<h3>Company</h3><a href="/about/">About Us</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a></aside>
<script>function toggleMenu(){{document.getElementById('drawer').classList.toggle('open');document.getElementById('ov').classList.toggle('open')}}</script>
<main>{body}</main>
<footer><div class="footgrid"><div><b>HireVaala.in</b><p>Private and government jobs with official apply links only. We never charge money for a job.<br><span class="hindi">Hindi me: Yahan sirf official link milenge, job ke badle paise kabhi mat do.</span></p></div>
<div><b>Jobs</b><a href="/">Home</a><a href="/private-jobs/">Private</a><a href="/govt-jobs/">Govt</a><a href="/fresher-jobs/">Freshers</a><a href="/walkin-jobs/">Walkin</a></div>
<div><b>State Jobs</b><a href="/state-jobs/">All States</a><a href="/telangana-govt-jobs/">Telangana</a><a href="/up-govt-jobs/">UP</a><a href="/bihar-govt-jobs/">Bihar</a><a href="/rajasthan-govt-jobs/">Rajasthan</a></div>
<div><b>Qualification</b><a href="/10th-pass-jobs/">10th Pass</a><a href="/12th-pass-jobs/">12th Pass</a><a href="/graduate-jobs/">Graduate</a><a href="/btech-jobs/">B.Tech</a></div>
<div><b>Exam</b><a href="/admit-card/">Admit Card</a><a href="/results/">Results</a><a href="/answer-key/">Answer Key</a><a href="/syllabus/">Syllabus</a></div>
<div><b>Daily Job Alerts</b><div class="chanbtns"><button type="button" class="wa" onclick="openSheet('wa','')">WhatsApp</button><button type="button" class="tg" onclick="openSheet('tg','')">Telegram</button></div><p class="hindi">Walkin, Private aur Govt channel — free join karein.</p></div>
<div><b>Company</b><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a></div></div>
<p style="text-align:center">© HireVaala.in</p></footer>
<nav class="bottomnav"><a href="/">🏠<br>Home</a><a href="/private-jobs/">💼<br>Private</a><a href="/govt-jobs/">🏛️<br>Govt</a><a href="/fresher-jobs/">🎓<br>Fresher</a><a href="/about/">ℹ️<br>About</a></nav>{sheet_html()}
</body></html>"""
def logo_img(j,big=False):
    for ext in ("png","webp","svg"):
        if os.path.exists(os.path.join(ROOT,"assets","logos",j["slug"]+"."+ext)):
            return f'<img class="clogo{" big" if big else ""}" src="/assets/logos/{j["slug"]}.{ext}" alt="{html.escape(j["company"])} logo" loading="lazy">'
    return ""
def card(j):
    return f"""<article class="card" data-search="{html.escape((j['company']+' '+j['role']+' '+j['location']+' '+j['qualification']).lower())}">
<span class="badge {'govt' if j['type']=='govt' else ''}">{'Government' if j['type']=='govt' else 'Private'}</span>
<div class="cardhead">{logo_img(j)}<h3><a href="/jobs/{j['slug']}/">{html.escape(j['company'])} — {html.escape(j['role'])}</a></h3></div>
<div class="meta">📍 {html.escape(j['location'])} · 🎓 {html.escape(j['qualification'])}<br>💼 {html.escape(j['experience'])} · Batch: {html.escape(j['batch'])}{(' · ⏰ Last date: '+html.escape(j['last_date'])) if j['last_date'] else ' · ⏰ Check latest openings on the official site'}</div>
<a class="btn alt" href="/jobs/{j['slug']}/">View Details</a></article>"""
def write(path,content):
    p=os.path.join(OUT,path.strip("/"),"index.html") if path!="/" else os.path.join(OUT,"index.html")
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p,"w").write(content);return path
urls=[]
priv=[j for j in jobs if j['type']=='private'];govt=[j for j in jobs if j['type']=='govt']
home=f"""<section class="hero"><h1>Latest Jobs Today — Private + Government</h1><p>Fresher jobs, Hyderabad walk-ins and all-India government jobs, with official apply links only.</p><p class="hindi">Hindi me: Roz ke naye private aur sarkari jobs yahan milenge, apply sirf official link se karein.</p>
<input class="search" id="q" placeholder="Search: company / role / city" oninput="filterJobs()"></section>
<div class="chips"><a class="chip" href="/fresher-jobs/">Freshers</a><a class="chip" href="/govt-jobs/">Govt Jobs</a><a class="chip" href="/hyderabad-jobs/">Hyderabad</a><a class="chip" href="/10th-pass-jobs/">10th Pass</a><a class="chip" href="/12th-pass-jobs/">12th Pass</a><a class="chip" href="/work-from-home-jobs/">Work From Home</a></div>
<p><b>{len(jobs)} verified official sources</b> · New jobs are added daily</p>{wa_box(['walkin','private','govt'])}
<h2>Latest Private Jobs</h2>{''.join(card(j) for j in priv)}
<h2>Latest Govt Jobs</h2>{''.join(card(j) for j in govt)}
<section class="sec"><div class="sec-head"><h2>🏛️ State Govt Jobs</h2><a href="/state-jobs/">View all states →</a></div><div class="grid">
<a class="tile" href="/telangana-govt-jobs/">Telangana</a><a class="tile" href="/andhra-pradesh-govt-jobs/">Andhra Pradesh</a><a class="tile" href="/up-govt-jobs/">Uttar Pradesh</a><a class="tile" href="/bihar-govt-jobs/">Bihar</a><a class="tile" href="/mp-govt-jobs/">Madhya Pradesh</a><a class="tile" href="/rajasthan-govt-jobs/">Rajasthan</a></div></section>
<section class="sec"><div class="sec-head"><h2>💼 Private Job Sections</h2><a href="/private-jobs/">View all private jobs →</a></div><div class="grid">
<a class="tile" href="/it-jobs/">IT Jobs</a><a class="tile" href="/bank-jobs/">Bank Jobs</a><a class="tile" href="/company-jobs/">Company-wise</a><a class="tile" href="/walkin-jobs/">Walkin</a><a class="tile" href="/work-from-home-jobs/">Work From Home</a><a class="tile" href="/2026-batch-jobs/">2026 Batch</a></div></section>
<h2>Find Jobs by Qualification</h2><p class="hindi">Hindi me: Apni padhai ke hisaab se job chunein.</p><div class="grid">
<a class="tile" href="/10th-pass-jobs/">10th Pass</a><a class="tile" href="/12th-pass-jobs/">12th Pass</a><a class="tile" href="/iti-jobs/">ITI</a><a class="tile" href="/diploma-jobs/">Diploma</a><a class="tile" href="/graduate-jobs/">Graduate</a><a class="tile" href="/btech-jobs/">B.Tech</a></div>
<h2>Admit Card · Result · Answer Key</h2><div class="grid"><a class="tile" href="/admit-card/">Admit Card</a><a class="tile" href="/results/">Results</a><a class="tile" href="/answer-key/">Answer Key</a><a class="tile" href="/syllabus/">Syllabus</a></div>
{wa_box(['walkin','private','govt'])}
<script>function filterJobs(){{let q=document.getElementById('q').value.toLowerCase();document.querySelectorAll('.card').forEach(c=>c.style.display=c.dataset.search.includes(q)?'':'none')}}</script>"""
urls.append(write("/",page("HireVaala — Private + Government Jobs India | Fresher Jobs Daily Update","Private fresher jobs, Hyderabad jobs and government jobs with official apply links only. New jobs added daily.",home,"/")))
hubs={"private-jobs":("Private Jobs India 2027 — Fresher & Experienced | Apply Online",priv),
"govt-jobs":("Govt Jobs 2027 — Government Jobs Online Form | Apply Online",govt),
"fresher-jobs":("Fresher Jobs 2027 — 2024/2025/2026 Batch | Apply Online",[j for j in jobs if 'fresher' in j['tags']]),
"hyderabad-jobs":("Jobs in Hyderabad 2027 — Fresher & Walkin | Apply Online",[j for j in jobs if 'hyderabad' in j['tags']]),
"walkin-jobs":("Walkin Jobs Today — Hyderabad, Bangalore, Gurgaon | Walk-in Interview",[j for j in jobs if 'walkin' in j['tags']]),
"hyderabad-walkin-jobs":("Hyderabad Walkin Jobs 2027 — Walk-in Interview in Hyderabad",[j for j in jobs if 'walkin-hyderabad' in j['tags']]),
"bangalore-walkin-jobs":("Bangalore Walkin Jobs 2027 — Walk-in Interview in Bangalore",[j for j in jobs if 'walkin-bangalore' in j['tags']]),
"gurgaon-walkin-jobs":("Gurgaon Walkin Jobs 2027 — Walk-in Interview in Gurgaon / Gurugram",[j for j in jobs if 'walkin-gurgaon' in j['tags']]),
"work-from-home-jobs":("Work From Home Jobs India 2027 | Apply Online",[j for j in jobs if 'work-from-home' in j['tags']]),
"10th-pass-jobs":("10th Pass Govt Jobs 2027 — Government Jobs | Apply Online",[j for j in jobs if '10th-pass' in j['tags']]),
"12th-pass-jobs":("12th Pass Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if '12th-pass' in j['tags']]),
"iti-jobs":("ITI Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if 'iti' in j['tags']]),
"diploma-jobs":("Diploma Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if 'diploma' in j['tags']]),
"graduate-jobs":("Graduate Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if 'graduate' in j['tags']]),
"btech-jobs":("B.Tech Jobs 2027 — Fresher Jobs | Apply Online",[j for j in jobs if 'btech' in j['tags']]),
"2026-batch-jobs":("2026 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2026-batch' in j['tags']]),
"state-jobs":("State Govt Jobs 2027 — Telangana, UP, Bihar, MP, Rajasthan Government Jobs",[j for j in jobs if 'state' in j['tags']]),
"telangana-govt-jobs":("Telangana Govt Jobs 2027 — TSPSC Government Jobs | Apply Online",[j for j in jobs if 'telangana' in j['tags']]),
"andhra-pradesh-govt-jobs":("Andhra Pradesh Govt Jobs 2027 — APPSC Government Jobs | Apply Online",[j for j in jobs if 'andhra-pradesh' in j['tags']]),
"up-govt-jobs":("UP Govt Jobs 2027 — UPPSC / UPSSSC Government Jobs | Apply Online",[j for j in jobs if 'up' in j['tags']]),
"bihar-govt-jobs":("Bihar Govt Jobs 2027 — BPSC Government Jobs | Apply Online",[j for j in jobs if 'bihar' in j['tags']]),
"mp-govt-jobs":("MP Govt Jobs 2027 — MPPSC Government Jobs | Apply Online",[j for j in jobs if 'mp' in j['tags']]),
"rajasthan-govt-jobs":("Rajasthan Govt Jobs 2027 — RPSC Government Jobs | Apply Online",[j for j in jobs if 'rajasthan' in j['tags']]),
"it-jobs":("IT Jobs India 2027 — Fresher Software Jobs | Apply Online",[j for j in jobs if 'it' in j['tags']]),
"bank-jobs":("Bank Jobs 2027 — IBPS, SBI Government Bank Jobs | Apply Online",[j for j in jobs if 'bank' in j['tags']]),
"company-jobs":("Company-wise Jobs — Infosys, TCS, Accenture, Cognizant | Apply Online",priv),
"2024-batch-jobs":("2024 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2024-batch' in j['tags']]),
"2025-batch-jobs":("2025 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2025-batch' in j['tags']]),
"admit-card":("Admit Card 2027 — Govt Exam Admit Card Download",govt),
"results":("Govt Exam Results 2027 — Government Exam Result",govt),
"answer-key":("Answer Key 2027 — Govt Exam Answer Key",govt),
"syllabus":("Govt Exam Syllabus 2027",govt)}
for slug,(title,js) in hubs.items():
    body=f"<p class=crumb><a href=\"/\">Home</a> &gt; {html.escape(title.split(chr(124))[0])}</p><h1>{html.escape(title.split('|')[0])}</h1><p>{len(js)} verified official sources. Every apply link goes to the official website.</p><p class=hindi>Hindi me: Har job ka apply link official website par hi jayega.</p>"+wa_box(hub_channels(slug))+("".join(card(j) for j in js) or "<p>New jobs will be added soon.</p>")
    urls.append(write(f"/{slug}/",page(title,title+" — Official apply links only on HireVaala.",body,f"/{slug}/")))

HUMAN_INTRO={
"hetero-walkin-hyderabad-2-jan-2027":"Hetero is holding a walk-in drive in Sanath Nagar, Hyderabad on 2 January for Quality Assurance and EHS roles in its API division. This one is for experienced pharma candidates, not freshers, so please check your years of experience honestly before travelling. Carry your resume and documents, reach within the given time, and remember Hetero itself says recruitment happens only through direct channels — no agency, no fee.",
"shodhana-laboratories-walkin-hyderabad-4-5-jan-2027":"Shodhana Laboratories is conducting walk-in interviews at Jeedimetla, Hyderabad on 4 and 5 January for QC, AR&D, R&D and Production. The good news for freshers is that Production is open from 0 years, so a degree holder starting out can genuinely attend. Other departments need experience. Please note the listing says male candidates only, and reach between 9:30 AM and 1:00 PM with your documents.",
"infosys-bpm-walkin-bangalore-4-jan-2027":"Infosys BPM is holding a walk-in in Electronic City, Bangalore on 4 January for MBA Finance freshers, for a Senior Process Executive role in merchant credit underwriting. Only freshers will be considered, so experienced candidates should not waste a trip. The reporting window is short, 10:00 to 11:30 AM, and laptops and cameras are not allowed inside. Carry your resume and ID, and confirm the drive on the official Infosys careers page before travelling.",
"genius-hrtech-trainee-walkin-gurgaon-jan-2027":"For ITI and Diploma freshers near Gurgaon, there is a NAPS trainee walk-in at IMT Manesar with 50 positions. Please understand clearly that this is a trainee position, not a permanent job offer, so ask HR about stipend, duration and terms before joining. The listing asks you to apply and call HR to confirm your interview first — do that before travelling, so your trip is not wasted.",
"rrb-group-d-cen-10-2026-level-1-jobs":"This is the big one many 10th-pass and ITI candidates wait for. RRB has issued an indicative notice for around 35,600 Level-1 posts under CEN 10/2026, and applications are expected from 5 January 2027. Please understand one thing clearly: this is a short notice, not the full notification. Exact eligibility, age and fee will come in the detailed notification on the official RRB website. Use this time to keep your Aadhaar and 10th certificate details matching, because RRB has specifically advised that.",
"western-railway-apprentice-6473-slots-2026-27":"If you have done ITI after 10th, Western Railway has opened 6,473 Act Apprentice training slots for 2026-27. I will say this honestly at the start: this is training under the Apprentices Act, not a permanent railway job, and nobody should sell it to you as one. Still, for an ITI candidate it is real workshop training with a stipend, and selection is on your 10th and ITI marks. Apply only for the trade in which you actually hold the ITI certificate.",
"eastern-railway-apprentice-3304-slots-2026-27":"Eastern Railway is taking 3,304 Act Apprentices across its divisions and workshops like Howrah, Sealdah and Asansol. Like every railway apprentice intake, this is training, not a regular job — I do not want anyone filling this form with a wrong expectation. If you are 10th pass with ITI and your marks are good, this is a fair chance because there is no written exam. Fill the form carefully, because there is no correction window after final submission.",
"nabard-grade-a-assistant-manager-158-posts-2026":"NABARD Grade A is a respected officer-level entry, and this time there are 158 Assistant Manager posts. The timeline is tight: form closes on 11 January and Phase I is on 1 February, so form and preparation have to run together. My advice is simple — first check the discipline-wise qualification in the official notification, because applying in the wrong discipline wastes your fee. If you truly fit, apply early and start preparing the same day.",
"upsrtc-bus-conductor-4087-posts-2026":"UPSRTC needs 4,087 bus conductors across 18 regions of Uttar Pradesh, and 12th-pass candidates can apply. But please read this part before you get excited: these are contractual posts and pay is linked to kilometres operated, it is not a fixed government salary scale. You also need a CCC certificate and active registration on the UP Sewayojan portal. If all that is clear to you and you still want it, apply only through the official Sugam Yatra portal.",
"uiic-assistant-400-posts-2026":"United India Insurance has opened 400 Assistant posts, and graduates from across India can apply. The one mistake I see every year is the state choice: you can apply for only one state, and you must know that state's regional language. So do not choose a state only because posts look more there. Choose where you can actually read, write and speak the language, then apply on the official UIIC website before 14 January.",
"oicl-administrative-officer-596-posts-2026":"Oriental Insurance is recruiting 596 Administrative Officers — 200 Generalist and 396 Specialist. This is an officer-level insurance job, so the competition will be serious and the prelims are very close after the form closes. Check two things first: your qualification result should be declared by 30 November 2026, and for specialist posts your degree must match the stream. If both are fine, do not delay the form, because preparation time is short.",
"mppsc-state-service-pre-2027-397-posts":"MPPSC has announced the State Service and State Forest Service Preliminary Examination 2027 for 397 posts. If you are preparing for Madhya Pradesh government jobs, this is the main door — Deputy Collector, DSP, Naib Tehsildar type posts come through this exam. The form closes on 8 January and prelims are on 7 February, so there is no time to waste. Fill the form on the official portal first, then give full focus to preparation.",
"up-police-sub-inspector-1668-posts-2026":"UP Police Sub Inspector is one of the most awaited forms for graduates in Uttar Pradesh, and this time there are 1,668 posts including PAC Platoon Commander. Time is very short — form and fee both close on 4 January. One Time Registration on the board website is compulsory, so if your OTR is not done, do that first today itself. And please, apply only on uppbpb.gov.in. Nobody can get you this job for money.",
"indian-navy-ssc-officer-jan-2028-270-posts":"If you are an engineering graduate and dream of wearing the uniform, the Indian Navy SSC Officer entry for the January 2028 course is open with 270 tentative vacancies. There is no application fee and no written exam — shortlisting is on your normalised degree marks, then SSB interview. Only unmarried men and women can apply. Read the entry-wise eligibility in the official notification carefully, choose your branch preferences wisely, and submit only one application.",
"infosys-fresher-jobs-official-careers":"If you have just finished your B.Tech, MCA or M.Sc and Infosys is on your list, this page is for you. I have kept everything simple here — who can apply, what to keep ready, and how to reach the official Infosys portal without falling for fake links. One honest thing first: this is not one single vacancy with a fixed last date. Infosys keeps opening roles for different batches, so the real opening for your batch is the one you see on their official careers portal.",
"tcs-fresher-jobs-official-careers":"TCS is usually the first company freshers ask about, and for good reason — they hire in large numbers. But please do not trust any email or WhatsApp message that promises a TCS job for money. TCS only takes applications through its own careers page. Below I have explained the whole process in easy words, so you can check your batch and qualification and then apply from the official page yourself.",
"amazon-india-jobs-official-careers":"Amazon India hires for many types of roles — some need a degree, some are open after 12th, and the location changes from role to role. Hyderabad and Bangalore come up often, but do not assume every role is in your city. Open the official Amazon jobs page, read the role properly, and apply only if the qualification and location actually suit you. That one habit will save you from most fake Amazon job messages.",
"ssc-govt-jobs-official-notifications":"Almost every government job aspirant has filled an SSC form at some point. SSC brings out different notifications through the year — some for 10th pass, some for 12th, some for graduates. There is no single last date that fits all of them. So my request is simple: whenever you see an SSC post that matches your qualification, open the official notification PDF on ssc.gov.in and read the age limit, fee and dates yourself before filling anything.",
"ibps-bank-jobs-official-notifications":"If a bank job is your target and you are a graduate, IBPS is the name you will keep hearing. IBPS conducts recruitment for public sector banks, and every notification has its own dates and conditions. Nobody can get you this job for money — whoever says that is lying. The only real way is the official notification on ibps.in, the online form, and the exam. I have explained that journey below in simple steps.",
"rrb-railway-jobs-official-notifications":"Railway jobs are among the most searched government jobs in India, and also among the most faked. You will see forwarded messages promising railway recruitment — please ignore them. Real railway forms come only through the official RRB portal of your zone. Whether you are 10th pass, ITI, diploma or a graduate, first check which post actually matches your qualification in the official notification, then fill the form.",
"upsc-govt-jobs-official-notifications":"UPSC needs no introduction. If you are a graduate and serious about civil services or other UPSC posts, you already know this is a long and disciplined journey. My job on this page is small: point you to the official source and remind you to read the notification fully. Eligibility, attempts, age — everything is written clearly there. Do not depend on summaries from random pages, including this one. The official notification is always final.",
"ncs-national-career-service-jobs":"Many people do not know about the NCS portal, and that is a pity, because it is a free Government of India portal where you can register and search for both private and government jobs. Registration does not cost anything. If someone asks you for money in the name of NCS, walk away. Create your profile with your own mobile number and email, keep it updated, and check openings that match your qualification.",
"telangana-govt-jobs-official-notifications":"For Telangana government jobs, TSPSC is the official commission to watch. Notifications come post by post — sometimes for graduates, sometimes for 12th or 10th pass candidates — and each one has its own last date and fee. I know waiting for a notification is frustrating, but please do not fill any form in a hurry without reading it. Check the official TSPSC website, read the PDF, and apply only when you are sure you are eligible.",
"andhra-pradesh-govt-jobs-official-notifications":"Andhra Pradesh aspirants, this page is your starting point for APPSC notifications. APPSC announces different posts at different times, so there is no one date I can honestly write here for all of them. What I can do is guide you to the official APPSC website and explain the process in simple words. Read the notification for the post you want, check your age and qualification, and then apply from the official site only.",
"up-govt-jobs-official-notifications":"Uttar Pradesh has a huge number of government job aspirants, and UPPSC notifications get a lot of attention — which also means a lot of fake news around them. Please do not believe any date or vacancy number you see on social media. The only place that matters is the official UPPSC website. Below I have kept the process simple: read the notification, check eligibility, fill the form on the official site, and save your receipt.",
"bihar-govt-jobs-official-notifications":"If you are preparing for Bihar government jobs, BPSC is the commission you will deal with again and again. Every BPSC notification is different — post, qualification, fee and last date all change. So instead of giving you a date that may be wrong tomorrow, I am giving you the correct way: go to the official BPSC website, open the notification for your post, read it fully, and apply from there. That is the safest habit you can build.",
"mp-govt-jobs-official-notifications":"Madhya Pradesh government job aspirants mostly wait for MPPSC notifications, and I understand that wait can feel long. When a notification does come, do not rush. MPPSC clearly writes the qualification, age limit, fee and last date in its official PDF. Read that first, honestly check whether you fit, and only then fill the form on the official MPPSC website. I have explained each step below so nothing feels confusing.",
"rajasthan-govt-jobs-official-notifications":"Rajasthan aspirants know RPSC well — it is the commission behind many state government recruitments. Like other PSCs, RPSC releases notifications post by post, so dates and conditions keep changing. My advice is the same as I give my own family: trust only the official RPSC website, read the notification yourself, and never pay anyone who promises selection. The full process is explained below in easy language.",
'accenture-fresher-jobs-official-careers':'Accenture is one of those names every fresher hears from seniors, and Hyderabad is one of its big locations. My honest advice: do not apply to ten roles in one day just because they are open. Open the official Accenture careers page, filter by your city and experience, read what the role actually needs, and apply only where you truly fit. Accenture itself says nobody ever needs to pay for a job there — so if a message asks for money, you already know it is fake.',
'cognizant-genc-fresher-jobs-official-careers':'Cognizant hires many freshers through its GenC programme, and Hyderabad is one of its important centres. Each drive is built for specific degrees and batches, so the batch condition matters a lot here. Before you get excited about any forwarded message, open the official Cognizant careers page and check whether a drive for your batch is actually open. That one check will save you from most fake GenC links floating around.',
'capgemini-fresher-jobs-official-careers':'Capgemini mostly brings in technical freshers through its Exceller programme with colleges, and it also lists roles on its official careers site. If your college placement cell is not running a drive, do not lose heart — keep checking the official job search for openings that match your passing year. And please remember, Capgemini does not charge any fee at any stage of hiring. Real emails come from the company, not from a personal Gmail address.',
'microsoft-jobs-hyderabad-official-careers':"If you live in Hyderabad, you have surely heard about Microsoft's big campus here. Roles keep opening and closing on the official Microsoft careers site, and every role asks for different skills and experience. So instead of trusting a screenshot someone forwarded, open the official Hyderabad page yourself, read the role properly, and apply only if your skills genuinely match. Microsoft never charges money for applying — that part is simple.",
'sbi-bank-jobs-official-careers':'SBI is the bank almost every banking aspirant dreams about, whether it is Clerk, PO or a specialist post. SBI publishes every recruitment only on its official careers page, under Current Openings. Dates and conditions change with every advertisement, so I will not write a guessed last date here. Open the official page, download the advertisement PDF, read it fully, and then fill the form calmly.',
'rbi-bank-jobs-official-notifications':'An RBI job carries a different respect, and that is exactly why fake RBI appointment letters keep circulating. RBI itself warns about this: real recruitment is advertised only on its official opportunities portal. Whether you are waiting for Grade B, Assistant or another post, trust only that portal. Read the official notification, check your age and qualification honestly, and apply from there alone.',
'india-post-gds-jobs-official-portal':'For many 10th-pass candidates, India Post GDS is a real and reachable government opportunity, because selection is generally based on your Class 10 marks rather than a written exam. But the form opens only in specific schedules, so timing matters. Keep your 10th marksheet and documents ready, and whenever a new schedule opens, apply only on the official India Post GDS portal. Do not pay any agent for this form.',
'isro-govt-jobs-official-notifications':'Working at ISRO is a dream for many students, but it is not only for scientists. ISRO also recruits technicians, technical assistants, assistants and other posts, so ITI, diploma and graduate candidates should also keep an eye on its careers page. Every advertisement has its own qualification and last date. Open the official ISRO current opportunities page, read the advertisement that matches your education, and apply from there.',
'lic-govt-jobs-official-careers':'LIC recruitment attracts huge attention whenever a notification comes, whether it is for AAO, ADO or assistant posts. That attention also brings a lot of rumours. Please do not believe any date or vacancy number unless you have seen it on the official LIC website under its careers section. Read the notification yourself, check your qualification and age, and fill the form only from the official site.',
'upsssc-up-govt-jobs-official-notifications':'For Uttar Pradesh government jobs below the PSC level, UPSSSC is the commission you will deal with most. It works through One Time Registration, so first make your OTR on the official website, then apply for recruitments as they open. Many posts need a valid PET score, so read each advertisement carefully. Dates keep changing from post to post — the official UPSSSC website is the only place I trust, and you should too.',
}

for j in jobs:
    title=f"{j['company']} {j['role']} | Apply Online — HireVaala"
    schema_obj={"@context":"https://schema.org","@type":"JobPosting","title":f"{j['company']} — {j['role']}",
      "description":f"{j['company']} {j['role']} in {j['location']}. Qualification: {j['qualification']}. Apply only on the official site.",
      "datePosted":datetime.date.today().isoformat(),"hiringOrganization":{"@type":"Organization","name":j['company']},
      "jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":j['location'],"addressCountry":"IN"}},
      "employmentType":"FULL_TIME"}
    if j['last_date']: schema_obj["validThrough"]=j['last_date']
    schema=f'<script type="application/ld+json">{json.dumps(schema_obj)}</script>'
    elig="".join(f"<li>✓ {html.escape(e)}</li>" for e in j['eligibility']);notfor="".join(f"<li>✗ {html.escape(e)}</li>" for e in j['not_for'])
    faq="".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q,a in j['faq'])
    rel="".join(card(x) for x in jobs if x['slug']!=j['slug'] and x['type']==j['type'])[:0] or "".join(card(x) for x in [y for y in jobs if y['slug']!=j['slug']][:3])
    is_govt=j['type']=='govt'
    about1=HUMAN_INTRO.get(j['slug'], f"Here is everything you need to know about {j['company']} openings, explained in simple words. Please check the latest opening on the official site before applying.")
    about2=("A small request before you go further: do not treat this page as the final word. I have explained things in easy language so you understand the process, but the official " + ("notification PDF" if is_govt else "job listing") + " is what finally counts. If anything here and the official page ever differ, always follow the official page. And yes — the apply button is placed right after the step-by-step process below, so you can read first and apply with a clear mind.")
    selection=(["First, read the official notification properly and honestly check whether you are eligible. This one step saves most rejections.","Then fill the online form on the official website. Pay the fee only if the notification asks for it, and only on that official site.","When the admit card is released, download it from the official website and check your exam centre and date.","Appear in the written exam or CBT on the given date. Carry your admit card and ID proof.","If you qualify, the next stages in the notification follow — document verification, medical test or interview, as applicable.","In the end, final selection is declared only by the recruiting organisation through its official result. Nobody else can promise it."] if is_govt else ["Start by creating your profile on the official careers portal with your own email and mobile number.","Apply only for roles that genuinely match your qualification, batch and skills. Applying everywhere rarely helps.","If your profile is shortlisted, the company itself will contact you for the next round.","Depending on the role, there may be an online test, a technical interview and an HR interview. Prepare calmly, one round at a time.","Keep your resume, marksheets and ID proof ready, because document verification is a normal part of joining.","Offer and joining details come only from the company through its official channels. If someone else is promising them, be careful."])
    sel_html="".join(f"<li>{html.escape(x)}</li>" for x in selection)
    extra_faq=[["Do I need to pay anything on HireVaala?","No, not a single rupee. HireVaala only explains the process and gives you the official link. If the official notification itself has an application fee, pay it only on the official website — never to any person."],
    ["My qualification is different. Should I still apply?",f"Honestly, no. This page is meant for candidates with {j['qualification']}. If that is not you, do not force it. Look for another opening on the official site that matches your education — that gives you a real chance."],
    ["I have applied. What should I do now?","Save your application receipt and registration number safely, take a screenshot or print if you can, and keep checking the official website and your registered email. Most updates come there first."],
    ["Where will I get the correct last date?","Only from the official listing or notification. I do not write a guessed date here because a wrong date can harm you. And one tip — do not wait for the last day, websites often slow down when everyone applies together."]]
    faq_all=j['faq']+extra_faq
    faq="".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q,a in faq_all)
    at=j.get('apply_type','portal')
    if at=='direct':
        apply_heading="Apply — Direct Official Form"; apply_btn="Apply Now (Direct Form)"
        apply_text="Click the button below and the <b>official application / registration form</b> will open directly. Fill it there only — do not pay anyone for this form."
        apply_hindi="Hindi me: Button dabate hi official form khulega, wahi bharein."
    elif at=='walkin':
        apply_heading="Walk-in — No Online Form"; apply_btn="Official Careers Page"
        apply_text="This is a <b>walk-in interview</b>, so there is no online application form. Reach the venue on the date and time given above with your resume and documents. The button below opens the company careers page so you can confirm details before travelling."
        apply_hindi="Hindi me: Yeh walk-in hai, online form nahi hai. Date par venue jaakar interview dein, jaane se pehle confirm kar lein."
    else:
        apply_heading="Apply on the Official Portal"; apply_btn="Official Apply Portal"
        apply_text="Click the button below to open the <b>official apply / job-search portal</b>. There, select this recruitment or role and then fill the application form. This organisation does not give a direct form link without selecting the post first."
        apply_hindi="Hindi me: Button se official portal khulega, wahan yehi post chun kar form bharein."
    body=f"""<p><a href="/">Home</a> &gt; <a href="/{j['type']}-jobs/">{j['type'].title()} Jobs</a> &gt; {html.escape(j['company'])}</p>
<h1>{logo_img(j,True)}{html.escape(j['company'])} — {html.escape(j['role'])}</h1><p class="meta">Company logo shown only to identify the employer; it belongs to {html.escape(j['company'])}. HireVaala is not affiliated with the company.</p><p class="meta">Verified ✓ {html.escape(j['verified'])} · Source: {html.escape(j['source'])}</p>
<p><a class="jump" href="#apply">⬇ Go to Apply Button</a></p>
<table><tr><th>Company / Organisation</th><td>{html.escape(j['company'])}</td></tr><tr><th>Role</th><td>{html.escape(j['role'])}</td></tr>
<tr><th>Location</th><td>{html.escape(j['location'])}</td></tr><tr><th>Qualification</th><td>{html.escape(j['qualification'])}</td></tr>
<tr><th>Batch</th><td>{html.escape(j['batch'])}</td></tr><tr><th>Experience</th><td>{html.escape(j['experience'])}</td></tr>
<tr><th>Job Type</th><td>{'Government Job' if is_govt else 'Private Job'}</td></tr>
<tr><th>Last Date</th><td>{html.escape(j['last_date']) if j['last_date'] else 'Check the latest listing / notification on the official site'}</td></tr>
<tr><th>Application Fee</th><td>{'As per the official notification. Pay only on the official website.' if is_govt else 'Applying on the official careers portal is free. Never pay anyone for a job.'}</td></tr>
<tr><th>Salary</th><td>{'As per the official notification for the post.' if is_govt else 'As per company policy and the role. Check the official listing.'}</td></tr></table>
<section class="jobsec"><h2>Let Me Explain This in Simple Words</h2><p>{html.escape(about1)}</p><p>{html.escape(about2)}</p><p class="hindi">Hindi me: Apply karne se pehle official notification / listing dhyaan se padh lein, kyunki har job ki shartein alag ho sakti hain.</p></section>
<section class="jobsec"><h2>Who Can Apply — Check Yourself Honestly</h2><p>Before you fill anything, take two minutes and check yourself against these points. It is much better to know now than to get rejected later.</p><ul>{elig}{notfor}<li>✓ Qualification needed: {html.escape(j['qualification'])}</li><li>✓ Location: {html.escape(j['location'])}</li><li>✓ Experience: {html.escape(j['experience'])}</li></ul>
<p>Check your qualification, batch or age limit, category documents and location one by one. If something does not match, please do not force the form for that post. Look for another opening that truly fits your profile — that is where your real chance is.</p><p class="hindi">Hindi me: Neeche di gayi shartein match karti hain to hi apply karein.</p></section>
<section class="jobsec"><h2>How Selection Generally Works</h2><p>The final process is decided by {html.escape(j['company'])} and written in the official {'notification' if is_govt else 'listing'}. In general, it goes like this:</p><ol>{sel_html}</ol><p class="hindi">Hindi me: Selection ka final process official notification / listing me hi diya hota hai, wahi follow karein.</p></section>
<section class="jobsec"><h2>How to Apply — Step by Step, No Confusion</h2><ol><li>Read this page calmly first. Do not hurry.</li><li>Check that your qualification ({html.escape(j['qualification'])}), batch and experience match what is asked.</li><li>Keep your photo, signature, resume and documents ready before you start the form.</li><li>Just below this process you will see the orange <b>Official Apply</b> button. Click it — it takes you to the official website of {html.escape(j['company'])}.</li><li>There, open the correct {'notification' if is_govt else 'job listing'} for the post you want.</li><li>Register or log in with your own mobile number and email id. Never use someone else's.</li><li>Fill the form slowly. Before submitting, recheck your name, date of birth, qualification and category.</li><li>Pay a fee only if the official notification asks for it, and only on the official website.</li><li>After submitting, save the receipt and note your registration number somewhere safe.</li><li>Then keep checking the official website and your email for admit card, test or interview updates.</li></ol><p class="hindi">Hindi me: Process ke just neeche wale orange button se official site par jaakar hi form bharein aur receipt save kar lein.</p></section>
<section class="applybox" id="apply"><h2>✅ Ready? {apply_heading}</h2><p>{apply_text}</p><p class="hindi">{apply_hindi}</p><a class="btn" href="{j['apply']}" rel="nofollow noopener" target="_blank">👉 {apply_btn} — {html.escape(j['company'])}</a><p class="meta">Official link: {html.escape(j['apply'])}</p></section>
{wa_box([job_channel(j)],"📲 Daily Alerts Like This Job on WhatsApp & Telegram")}<section class="jobsec"><h2>Keep These Documents Ready</h2><p>Most form-filling stress comes from searching for documents at the last moment. Keep these ready in one folder:</p><ul><li>Updated resume (mainly for private jobs)</li><li>Recent passport-size photo</li><li>Signature scan (mainly for government forms)</li><li>10th, 12th and degree marksheets / certificates</li><li>Government ID proof, such as Aadhaar card</li><li>Category certificate, if it applies to you</li><li>Your own active mobile number and email id</li></ul><div class="likepdfbox"><h3>📄 Free Photo, Signature &amp; PDF Tools</h3><p>Need to resize your photo or signature for the form? Use the free tools on LikePDF — it takes a minute.</p><a class="likepdfbtn" href="https://www.likepdf.in/" target="_blank" rel="noopener">👉 Open LikePDF — Free Tools</a><p class="hindi">Hindi me: Photo aur signature ka size set karne ke liye upar wale blue button par click karein.</p></div><p class="hindi">Hindi me: Form bharne se pehle photo, signature aur documents ready rakhein, taaki last time par dikkat na ho.</p></section>
<section class="jobsec"><h2>A Few Honest Tips From My Side</h2><ul><li>Apply early if you can. The last day is always crowded and websites slow down.</li><li>Use your own mobile number and email, so every update reaches you directly.</li><li>Write your name and date of birth exactly as they appear in your certificates.</li><li>Upload a clear photo and signature, in the size the form asks for.</li><li>Read the eligibility once more before final submission. One wrong detail can reject a good candidate.</li><li>Save the receipt, registration number and a copy of the filled form.</li></ul><p class="hindi">Hindi me: Form jaldi aur sahi bharein, galti hone par form reject ho sakta hai.</p></section>
<div class="warn">⚠️ <b>One serious warning:</b> never pay money to get a job. HireVaala never charges anything, and no real company or government department sells jobs like that. Apply only through the official button given above, right after the process.<br><span class="hindi">Hindi me: Koi paise mange to samjho fake hai.</span></div>
<section class="jobsec"><h2>Questions People Usually Ask</h2>{faq}</section>
<h2>Related Jobs</h2>{rel}
"""
    urls.append(write(f"/jobs/{j['slug']}/",page(title,f"{j['company']} {j['role']} — {j['qualification']}, {j['location']}. Official apply link on HireVaala.",body,f"/jobs/{j['slug']}/",schema)))
trust={"about":("About HireVaala","HireVaala.in shares private fresher jobs and government job information from official sources only. We do not guarantee any job and we never charge money."),
"contact":("Contact HireVaala","If you find any wrong information, please tell us. Our contact email will be updated soon."),
"privacy-policy":("Privacy Policy","We do not sell your personal data. Cookies may be used on this site for ads."),
"terms":("Terms of Use","HireVaala provides information only. Applications are submitted on the official website. We correct wrong information when we find it, but the official notification is always the final source."),
"disclaimer":("Disclaimer","HireVaala is not connected with any government department or company. Always read the official notification before applying. We never charge money for a job.")}
for slug,(t,txt) in trust.items():
    extra="<h2>What We Do</h2><p>Every day we check private fresher jobs, Hyderabad walk-ins and government jobs from official sources and explain them in simple English.</p><p class=hindi>Hindi me: Hum roz official source se job check karke asaan bhasha me samjhate hain.</p><h2>What We Do Not Do</h2><p>No job guarantee, no fees, and no fake vacancies.</p>" if slug=="about" else ""
    urls.append(write(f"/{slug}/",page(t+" | HireVaala",txt,f"<p class=crumb><a href=\"/\">Home</a> &gt; {t}</p><h1>{t}</h1><p>{txt}</p>{extra}",f"/{slug}/")))
logo_svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b2a5b"/><stop offset="1" stop-color="#0b5cad"/></linearGradient></defs><rect width="64" height="64" rx="14" fill="url(#g)"/><path d="M18 14v36M46 14v36M18 32h28" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M32 32l7 7 13-15" fill="none" stroke="#ffb703" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
open(os.path.join(OUT,"logo.svg"),"w").write(logo_svg)
today=datetime.date.today().isoformat()
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)+"\n</urlset>"
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
if os.path.isdir(os.path.join(ROOT,"assets")): shutil.copytree(os.path.join(ROOT,"assets"),os.path.join(OUT,"assets"),dirs_exist_ok=True)
print(f"Built {len(urls)} pages, {len(jobs)} jobs -> {OUT}")
