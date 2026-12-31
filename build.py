#!/usr/bin/env python3
"""HireVaala static site generator. Edit data/jobs.json, run: python3 build.py"""
import json, os, html, datetime
BASE="https://hirevaala.in"; ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,"site")
jobs=json.load(open(os.path.join(ROOT,"data/jobs.json")))
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f4f7fb;color:#14213d;line-height:1.55}
a{color:#0b5cad;text-decoration:none}header{background:#0b2a5b;color:#fff;padding:14px 16px;position:sticky;top:0;z-index:9}
header .wrap{max-width:1000px;margin:auto;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.logo{font-size:24px;font-weight:800;color:#fff;display:inline-flex;align-items:center;gap:9px}.logo span{color:#ffb703}.logo img{width:38px;height:38px;border-radius:10px}.sec{margin:28px 0}.sec-head{display:flex;justify-content:space-between;align-items:center}.sec-head a{font-weight:800}nav a{color:#dbeafe;margin-left:14px;font-weight:600}
main{max-width:1000px;margin:auto;padding:18px 14px 90px}.hero{background:linear-gradient(135deg,#0b2a5b,#0b5cad);color:#fff;border-radius:18px;padding:26px 20px}
.hero h1{margin:0 0 8px;font-size:30px;line-height:1.2}.search{width:100%;padding:14px;border:0;border-radius:12px;font-size:16px;margin-top:14px}
.chips{margin:14px 0}.chip{display:inline-block;background:#fff;border:1px solid #cbd5e1;border-radius:999px;padding:7px 13px;margin:3px;font-weight:600}
.card{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:16px;margin:12px 0}
.badge{display:inline-block;background:#e0f2fe;color:#075985;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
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
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website"><link rel="icon" href="/logo.svg" type="image/svg+xml">
<style>{CSS}</style>{schema}</head><body>
<header><div class="wrap"><button class="iconbtn" aria-label="Menu" onclick="toggleMenu()">☰</button><a class="logo" href="/"><img src="/logo.svg" alt="HireVaala logo">Hire<span>Vaala</span></a><nav><a href="/">Home</a><a href="/private-jobs/">Private</a><a href="/govt-jobs/">Govt</a><a href="/fresher-jobs/">Freshers</a><a href="/state-jobs/">State Jobs</a><a href="/hyderabad-jobs/">Hyderabad</a><a href="/about/">About</a></nav></div></header>
<div class="overlay" id="ov" onclick="toggleMenu()"></div>
<aside class="drawer" id="drawer"><button class="iconbtn" style="color:#14213d;float:right" onclick="toggleMenu()">✕</button><a class="logo" style="color:#0b2a5b" href="/"><img src="/logo.svg" alt="HireVaala logo">Hire<span>Vaala</span></a>
<h3>Jobs</h3><a href="/">🏠 Home</a><a href="/private-jobs/">Private Jobs</a><a href="/govt-jobs/">Government Jobs</a><a href="/fresher-jobs/">Fresher Jobs</a><a href="/hyderabad-jobs/">Hyderabad Jobs</a><a href="/walkin-jobs/">Walkin Jobs</a><a href="/work-from-home-jobs/">Work From Home</a>
<h3>State Jobs</h3><a href="/state-jobs/">All State Jobs</a><a href="/telangana-govt-jobs/">Telangana</a><a href="/andhra-pradesh-govt-jobs/">Andhra Pradesh</a><a href="/up-govt-jobs/">Uttar Pradesh</a><a href="/bihar-govt-jobs/">Bihar</a><a href="/mp-govt-jobs/">Madhya Pradesh</a><a href="/rajasthan-govt-jobs/">Rajasthan</a>
<h3>Private Sections</h3><a href="/it-jobs/">IT Jobs</a><a href="/bank-jobs/">Bank Jobs</a><a href="/company-jobs/">Company-wise Jobs</a><a href="/2024-batch-jobs/">2024 Batch</a><a href="/2025-batch-jobs/">2025 Batch</a>
<h3>Qualification</h3><a href="/10th-pass-jobs/">10th Pass</a><a href="/12th-pass-jobs/">12th Pass</a><a href="/iti-jobs/">ITI</a><a href="/diploma-jobs/">Diploma</a><a href="/graduate-jobs/">Graduate</a><a href="/btech-jobs/">B.Tech</a><a href="/2026-batch-jobs/">2026 Batch</a>
<h3>Exam</h3><a href="/admit-card/">Admit Card</a><a href="/results/">Results</a><a href="/answer-key/">Answer Key</a><a href="/syllabus/">Syllabus</a>
<h3>Company</h3><a href="/about/">About Us</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a></aside>
<script>function toggleMenu(){{document.getElementById('drawer').classList.toggle('open');document.getElementById('ov').classList.toggle('open')}}</script>
<main>{body}</main>
<footer><div class="footgrid"><div><b>HireVaala.in</b><p>Private and government jobs with official apply links only. We never charge money for a job.<br><span class="hindi">Hindi me: Yahan sirf official link milenge, job ke badle paise kabhi mat do.</span></p></div>
<div><b>Jobs</b><a href="/">Home</a><a href="/private-jobs/">Private</a><a href="/govt-jobs/">Govt</a><a href="/fresher-jobs/">Freshers</a><a href="/walkin-jobs/">Walkin</a></div>
<div><b>State Jobs</b><a href="/state-jobs/">All States</a><a href="/telangana-govt-jobs/">Telangana</a><a href="/up-govt-jobs/">UP</a><a href="/bihar-govt-jobs/">Bihar</a><a href="/rajasthan-govt-jobs/">Rajasthan</a></div>
<div><b>Qualification</b><a href="/10th-pass-jobs/">10th Pass</a><a href="/12th-pass-jobs/">12th Pass</a><a href="/graduate-jobs/">Graduate</a><a href="/btech-jobs/">B.Tech</a></div>
<div><b>Exam</b><a href="/admit-card/">Admit Card</a><a href="/results/">Results</a><a href="/answer-key/">Answer Key</a><a href="/syllabus/">Syllabus</a></div>
<div><b>Company</b><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a></div></div>
<p style="text-align:center">© HireVaala.in</p></footer>
<nav class="bottomnav"><a href="/">🏠<br>Home</a><a href="/private-jobs/">💼<br>Private</a><a href="/govt-jobs/">🏛️<br>Govt</a><a href="/fresher-jobs/">🎓<br>Fresher</a><a href="/about/">ℹ️<br>About</a></nav>
</body></html>"""
def card(j):
    return f"""<article class="card" data-search="{html.escape((j['company']+' '+j['role']+' '+j['location']+' '+j['qualification']).lower())}">
<span class="badge {'govt' if j['type']=='govt' else ''}">{'Government' if j['type']=='govt' else 'Private'}</span>
<h3><a href="/jobs/{j['slug']}/">{html.escape(j['company'])} — {html.escape(j['role'])}</a></h3>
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
<p><b>{len(jobs)} verified official sources</b> · New jobs are added daily</p>
<h2>Latest Private Jobs</h2>{''.join(card(j) for j in priv)}
<h2>Latest Govt Jobs</h2>{''.join(card(j) for j in govt)}
<section class="sec"><div class="sec-head"><h2>🏛️ State Govt Jobs</h2><a href="/state-jobs/">View all states →</a></div><div class="grid">
<a class="tile" href="/telangana-govt-jobs/">Telangana</a><a class="tile" href="/andhra-pradesh-govt-jobs/">Andhra Pradesh</a><a class="tile" href="/up-govt-jobs/">Uttar Pradesh</a><a class="tile" href="/bihar-govt-jobs/">Bihar</a><a class="tile" href="/mp-govt-jobs/">Madhya Pradesh</a><a class="tile" href="/rajasthan-govt-jobs/">Rajasthan</a></div></section>
<section class="sec"><div class="sec-head"><h2>💼 Private Job Sections</h2><a href="/private-jobs/">View all private jobs →</a></div><div class="grid">
<a class="tile" href="/it-jobs/">IT Jobs</a><a class="tile" href="/bank-jobs/">Bank Jobs</a><a class="tile" href="/company-jobs/">Company-wise</a><a class="tile" href="/walkin-jobs/">Walkin</a><a class="tile" href="/work-from-home-jobs/">Work From Home</a><a class="tile" href="/2026-batch-jobs/">2026 Batch</a></div></section>
<h2>Find Jobs by Qualification</h2><p class="hindi">Hindi me: Apni padhai ke hisaab se job chunein.</p><div class="grid">
<a class="tile" href="/10th-pass-jobs/">10th Pass</a><a class="tile" href="/12th-pass-jobs/">12th Pass</a><a class="tile" href="/iti-jobs/">ITI</a><a class="tile" href="/diploma-jobs/">Diploma</a><a class="tile" href="/graduate-jobs/">Graduate</a><a class="tile" href="/btech-jobs/">B.Tech</a></div>
<h2>Admit Card · Result · Answer Key</h2><div class="grid"><a class="tile" href="/admit-card/">Admit Card</a><a class="tile" href="/results/">Results</a><a class="tile" href="/answer-key/">Answer Key</a><a class="tile" href="/syllabus/">Syllabus</a></div>
<div class="wa" style="margin-top:20px"><h2>📲 Get Daily Job Alerts on WhatsApp</h2><p>Channel link coming soon.</p><p class="hindi">Hindi me: Roz job alert ke liye WhatsApp channel jald aayega.</p></div>
<script>function filterJobs(){{let q=document.getElementById('q').value.toLowerCase();document.querySelectorAll('.card').forEach(c=>c.style.display=c.dataset.search.includes(q)?'':'none')}}</script>"""
urls.append(write("/",page("HireVaala — Private + Government Jobs India | Fresher Jobs Daily Update","Private fresher jobs, Hyderabad jobs and government jobs with official apply links only. New jobs added daily.",home,"/")))
hubs={"private-jobs":("Private Jobs India 2027 — Fresher & Experienced | Apply Online",priv),
"govt-jobs":("Govt Jobs 2027 — Government Jobs Online Form | Apply Online",govt),
"fresher-jobs":("Fresher Jobs 2027 — 2024/2025/2026 Batch | Apply Online",[j for j in jobs if 'fresher' in j['tags']]),
"hyderabad-jobs":("Jobs in Hyderabad 2027 — Fresher & Walkin | Apply Online",[j for j in jobs if 'hyderabad' in j['tags']]),
"walkin-jobs":("Walkin Jobs Today — Hyderabad & India",[j for j in jobs if 'hyderabad' in j['tags']]),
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
"company-jobs":("Company-wise Jobs — Infosys, TCS, Amazon | Apply Online",priv),
"2024-batch-jobs":("2024 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2024-batch' in j['tags']]),
"2025-batch-jobs":("2025 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2025-batch' in j['tags']]),
"admit-card":("Admit Card 2027 — Govt Exam Admit Card Download",govt),
"results":("Govt Exam Results 2027 — Government Exam Result",govt),
"answer-key":("Answer Key 2027 — Govt Exam Answer Key",govt),
"syllabus":("Govt Exam Syllabus 2027",govt)}
for slug,(title,js) in hubs.items():
    body=f"<p class=crumb><a href=\"/\">Home</a> &gt; {html.escape(title.split(chr(124))[0])}</p><h1>{html.escape(title.split('|')[0])}</h1><p>{len(js)} verified official sources. Every apply link goes to the official website.</p><p class=hindi>Hindi me: Har job ka apply link official website par hi jayega.</p>"+("".join(card(j) for j in js) or "<p>New jobs will be added soon.</p>")
    urls.append(write(f"/{slug}/",page(title,title+" — Official apply links only on HireVaala.",body,f"/{slug}/")))

HUMAN_INTRO={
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
    body=f"""<p><a href="/">Home</a> &gt; <a href="/{j['type']}-jobs/">{j['type'].title()} Jobs</a> &gt; {html.escape(j['company'])}</p>
<h1>{html.escape(j['company'])} — {html.escape(j['role'])}</h1><p class="meta">Verified ✓ {html.escape(j['verified'])} · Source: {html.escape(j['source'])}</p>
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
<section class="applybox" id="apply"><h2>✅ Ready? Apply on the Official Website</h2><p>You have read the full process above. If you are eligible, click the button below — it will take you straight to the <b>official website of {html.escape(j['company'])}</b>. Apply there only.</p><p class="hindi">Hindi me: Upar ka pura process padhne ke baad hi is button se official site par apply karein.</p><a class="btn" href="{j['apply']}" rel="nofollow noopener" target="_blank">👉 Official Apply — {html.escape(j['company'])}</a><p class="meta">Official website: {html.escape(j['apply'])}</p></section>
<section class="jobsec"><h2>Keep These Documents Ready</h2><p>Most form-filling stress comes from searching for documents at the last moment. Keep these ready in one folder:</p><ul><li>Updated resume (mainly for private jobs)</li><li>Recent passport-size photo</li><li>Signature scan (mainly for government forms)</li><li>10th, 12th and degree marksheets / certificates</li><li>Government ID proof, such as Aadhaar card</li><li>Category certificate, if it applies to you</li><li>Your own active mobile number and email id</li></ul><div class="likepdfbox"><h3>📄 Free Photo, Signature &amp; PDF Tools</h3><p>Need to resize your photo or signature for the form? Use the free tools on LikePDF — it takes a minute.</p><a class="likepdfbtn" href="https://www.likepdf.in/" target="_blank" rel="noopener">👉 Open LikePDF — Free Tools</a><p class="hindi">Hindi me: Photo aur signature ka size set karne ke liye upar wale blue button par click karein.</p></div><p class="hindi">Hindi me: Form bharne se pehle photo, signature aur documents ready rakhein, taaki last time par dikkat na ho.</p></section>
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
print(f"Built {len(urls)} pages, {len(jobs)} jobs -> {OUT}")
