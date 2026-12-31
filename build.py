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
.footgrid a{display:block;margin:6px 0}.crumb{font-size:14px;color:#64748b}
@media(min-width:700px){.bottomnav{display:none}}
.sticky{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #e2e8f0;padding:10px;display:flex;gap:10px;justify-content:center}
.sticky a{flex:1;max-width:300px;text-align:center}@media(min-width:700px){.iconbtn{background:none;border:0;color:#fff;font-size:26px;cursor:pointer;padding:4px 8px}
.drawer{position:fixed;top:0;left:-300px;width:280px;height:100%;background:#fff;z-index:50;transition:left .25s;overflow:auto;padding:18px;box-shadow:2px 0 20px rgba(0,0,0,.2)}
.drawer.open{left:0}.drawer a{display:block;padding:11px 6px;color:#14213d;font-weight:600;border-bottom:1px solid #eef2f7}
.drawer h3{margin:18px 0 4px;color:#0b5cad}.overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:49}.overlay.open{display:block}
.bottomnav{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #e2e8f0;display:flex;z-index:40}
.bottomnav a{flex:1;text-align:center;padding:9px 2px;font-size:12px;font-weight:700;color:#334155}
.footgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px;max-width:1000px;margin:auto}
.footgrid a{display:block;margin:6px 0}.crumb{font-size:14px;color:#64748b}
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
<h3>Jobs</h3><a href="/">🏠 Home</a><a href="/private-jobs/">Private Jobs</a><a href="/govt-jobs/">Govt / Sarkari Jobs</a><a href="/fresher-jobs/">Fresher Jobs</a><a href="/hyderabad-jobs/">Hyderabad Jobs</a><a href="/walkin-jobs/">Walkin Jobs</a><a href="/work-from-home-jobs/">Work From Home</a>
<h3>State Jobs</h3><a href="/state-jobs/">Sab State Jobs</a><a href="/telangana-govt-jobs/">Telangana</a><a href="/andhra-pradesh-govt-jobs/">Andhra Pradesh</a><a href="/up-govt-jobs/">Uttar Pradesh</a><a href="/bihar-govt-jobs/">Bihar</a><a href="/mp-govt-jobs/">Madhya Pradesh</a><a href="/rajasthan-govt-jobs/">Rajasthan</a>
<h3>Private Sections</h3><a href="/it-jobs/">IT Jobs</a><a href="/bank-jobs/">Bank Jobs</a><a href="/company-jobs/">Company-wise Jobs</a><a href="/2024-batch-jobs/">2024 Batch</a><a href="/2025-batch-jobs/">2025 Batch</a>
<h3>Qualification</h3><a href="/10th-pass-jobs/">10th Pass</a><a href="/12th-pass-jobs/">12th Pass</a><a href="/iti-jobs/">ITI</a><a href="/diploma-jobs/">Diploma</a><a href="/graduate-jobs/">Graduate</a><a href="/btech-jobs/">B.Tech</a><a href="/2026-batch-jobs/">2026 Batch</a>
<h3>Exam</h3><a href="/admit-card/">Admit Card</a><a href="/results/">Results</a><a href="/answer-key/">Answer Key</a><a href="/syllabus/">Syllabus</a>
<h3>Company</h3><a href="/about/">About Us</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a></aside>
<script>function toggleMenu(){{document.getElementById('drawer').classList.toggle('open');document.getElementById('ov').classList.toggle('open')}}</script>
<main>{body}</main>
<footer><div class="footgrid"><div><b>HireVaala.in</b><p>Private + Sarkari jobs, sirf official link ke saath. Hum job ke badle paise nahi lete.</p></div>
<div><b>Jobs</b><a href="/">Home</a><a href="/private-jobs/">Private</a><a href="/govt-jobs/">Govt</a><a href="/fresher-jobs/">Freshers</a><a href="/walkin-jobs/">Walkin</a></div>
<div><b>State Jobs</b><a href="/state-jobs/">Sab State</a><a href="/telangana-govt-jobs/">Telangana</a><a href="/up-govt-jobs/">UP</a><a href="/bihar-govt-jobs/">Bihar</a><a href="/rajasthan-govt-jobs/">Rajasthan</a></div>
<div><b>Qualification</b><a href="/10th-pass-jobs/">10th Pass</a><a href="/12th-pass-jobs/">12th Pass</a><a href="/graduate-jobs/">Graduate</a><a href="/btech-jobs/">B.Tech</a></div>
<div><b>Exam</b><a href="/admit-card/">Admit Card</a><a href="/results/">Results</a><a href="/answer-key/">Answer Key</a><a href="/syllabus/">Syllabus</a></div>
<div><b>Company</b><a href="/about/">About</a><a href="/contact/">Contact</a><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a></div></div>
<p style="text-align:center">© HireVaala.in</p></footer>
<nav class="bottomnav"><a href="/">🏠<br>Home</a><a href="/private-jobs/">💼<br>Private</a><a href="/govt-jobs/">🏛️<br>Govt</a><a href="/fresher-jobs/">🎓<br>Fresher</a><a href="/about/">ℹ️<br>About</a></nav>
</body></html>"""
def card(j):
    return f"""<article class="card" data-search="{html.escape((j['company']+' '+j['role']+' '+j['location']+' '+j['qualification']).lower())}">
<span class="badge {'govt' if j['type']=='govt' else ''}">{'Sarkari' if j['type']=='govt' else 'Private'}</span>
<h3><a href="/jobs/{j['slug']}/">{html.escape(j['company'])} — {html.escape(j['role'])}</a></h3>
<div class="meta">📍 {html.escape(j['location'])} · 🎓 {html.escape(j['qualification'])}<br>💼 {html.escape(j['experience'])} · Batch: {html.escape(j['batch'])}{(' · ⏰ Last date: '+html.escape(j['last_date'])) if j['last_date'] else ' · ⏰ Latest openings official site par check karein'}</div>
<a class="btn alt" href="/jobs/{j['slug']}/">Details dekho</a><a class="btn" href="{j['apply']}" rel="nofollow noopener" target="_blank">Official Apply →</a></article>"""
def write(path,content):
    p=os.path.join(OUT,path.strip("/"),"index.html") if path!="/" else os.path.join(OUT,"index.html")
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p,"w").write(content);return path
urls=[]
priv=[j for j in jobs if j['type']=='private'];govt=[j for j in jobs if j['type']=='govt']
home=f"""<section class="hero"><h1>Aaj ke naye jobs — Private + Sarkari</h1><p>Freshers, Hyderabad walkin aur all-India govt jobs. Har job sirf official link ke saath.</p>
<input class="search" id="q" placeholder="Search: company / role / city" oninput="filterJobs()"></section>
<div class="chips"><a class="chip" href="/fresher-jobs/">Freshers</a><a class="chip" href="/govt-jobs/">Govt Jobs</a><a class="chip" href="/hyderabad-jobs/">Hyderabad</a><a class="chip" href="/10th-pass-jobs/">10th Pass</a><a class="chip" href="/12th-pass-jobs/">12th Pass</a><a class="chip" href="/work-from-home-jobs/">Work From Home</a></div>
<p><b>{len(jobs)} verified official sources</b> · Roz naye jobs add honge</p>
<h2>Latest Private Jobs</h2>{''.join(card(j) for j in priv)}
<h2>Latest Govt Jobs</h2>{''.join(card(j) for j in govt)}
<section class="sec"><div class="sec-head"><h2>🏛️ State Govt Jobs</h2><a href="/state-jobs/">Sab state dekho →</a></div><div class="grid">
<a class="tile" href="/telangana-govt-jobs/">Telangana</a><a class="tile" href="/andhra-pradesh-govt-jobs/">Andhra Pradesh</a><a class="tile" href="/up-govt-jobs/">Uttar Pradesh</a><a class="tile" href="/bihar-govt-jobs/">Bihar</a><a class="tile" href="/mp-govt-jobs/">Madhya Pradesh</a><a class="tile" href="/rajasthan-govt-jobs/">Rajasthan</a></div></section>
<section class="sec"><div class="sec-head"><h2>💼 Private Job Sections</h2><a href="/private-jobs/">Sab private →</a></div><div class="grid">
<a class="tile" href="/it-jobs/">IT Jobs</a><a class="tile" href="/bank-jobs/">Bank Jobs</a><a class="tile" href="/company-jobs/">Company-wise</a><a class="tile" href="/walkin-jobs/">Walkin</a><a class="tile" href="/work-from-home-jobs/">Work From Home</a><a class="tile" href="/2026-batch-jobs/">2026 Batch</a></div></section>
<h2>Qualification se job dhundo</h2><div class="grid">
<a class="tile" href="/10th-pass-jobs/">10th Pass</a><a class="tile" href="/12th-pass-jobs/">12th Pass</a><a class="tile" href="/iti-jobs/">ITI</a><a class="tile" href="/diploma-jobs/">Diploma</a><a class="tile" href="/graduate-jobs/">Graduate</a><a class="tile" href="/btech-jobs/">B.Tech</a></div>
<h2>Admit Card · Result · Answer Key</h2><div class="grid"><a class="tile" href="/admit-card/">Admit Card</a><a class="tile" href="/results/">Results</a><a class="tile" href="/answer-key/">Answer Key</a><a class="tile" href="/syllabus/">Syllabus</a></div>
<div class="wa" style="margin-top:20px"><h2>📲 WhatsApp par roz job alert pao</h2><p>Channel link jald aa raha hai.</p></div>
<script>function filterJobs(){{let q=document.getElementById('q').value.toLowerCase();document.querySelectorAll('.card').forEach(c=>c.style.display=c.dataset.search.includes(q)?'':'none')}}</script>"""
urls.append(write("/",page("HireVaala — Private + Govt Jobs India | Fresher, Sarkari Naukri Daily Update","Private fresher jobs, Hyderabad jobs aur sarkari naukri — sirf official apply link ke saath. Roz naye jobs.",home,"/")))
hubs={"private-jobs":("Private Jobs India 2027 — Fresher & Experienced | Apply Online",priv),
"govt-jobs":("Govt Jobs 2027 — Sarkari Naukri Online Form | Apply Online",govt),
"fresher-jobs":("Fresher Jobs 2027 — 2024/2025/2026 Batch | Apply Online",[j for j in jobs if 'fresher' in j['tags']]),
"hyderabad-jobs":("Jobs in Hyderabad 2027 — Fresher & Walkin | Apply Online",[j for j in jobs if 'hyderabad' in j['tags']]),
"walkin-jobs":("Walkin Jobs Today — Hyderabad & India",[j for j in jobs if 'hyderabad' in j['tags']]),
"work-from-home-jobs":("Work From Home Jobs India 2027 | Apply Online",[j for j in jobs if 'work-from-home' in j['tags']]),
"10th-pass-jobs":("10th Pass Govt Jobs 2027 — Sarkari Naukri | Apply Online",[j for j in jobs if '10th-pass' in j['tags']]),
"12th-pass-jobs":("12th Pass Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if '12th-pass' in j['tags']]),
"iti-jobs":("ITI Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if 'iti' in j['tags']]),
"diploma-jobs":("Diploma Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if 'diploma' in j['tags']]),
"graduate-jobs":("Graduate Jobs 2027 — Govt & Private | Apply Online",[j for j in jobs if 'graduate' in j['tags']]),
"btech-jobs":("B.Tech Jobs 2027 — Fresher Jobs | Apply Online",[j for j in jobs if 'btech' in j['tags']]),
"2026-batch-jobs":("2026 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2026-batch' in j['tags']]),
"state-jobs":("State Govt Jobs 2027 — Telangana, UP, Bihar, MP, Rajasthan Sarkari Naukri",[j for j in jobs if 'state' in j['tags']]),
"telangana-govt-jobs":("Telangana Govt Jobs 2027 — TSPSC Sarkari Naukri | Apply Online",[j for j in jobs if 'telangana' in j['tags']]),
"andhra-pradesh-govt-jobs":("Andhra Pradesh Govt Jobs 2027 — APPSC Sarkari Naukri | Apply Online",[j for j in jobs if 'andhra-pradesh' in j['tags']]),
"up-govt-jobs":("UP Govt Jobs 2027 — UPPSC / UPSSSC Sarkari Naukri | Apply Online",[j for j in jobs if 'up' in j['tags']]),
"bihar-govt-jobs":("Bihar Govt Jobs 2027 — BPSC Sarkari Naukri | Apply Online",[j for j in jobs if 'bihar' in j['tags']]),
"mp-govt-jobs":("MP Govt Jobs 2027 — MPPSC Sarkari Naukri | Apply Online",[j for j in jobs if 'mp' in j['tags']]),
"rajasthan-govt-jobs":("Rajasthan Govt Jobs 2027 — RPSC Sarkari Naukri | Apply Online",[j for j in jobs if 'rajasthan' in j['tags']]),
"it-jobs":("IT Jobs India 2027 — Fresher Software Jobs | Apply Online",[j for j in jobs if 'it' in j['tags']]),
"bank-jobs":("Bank Jobs 2027 — IBPS, SBI Sarkari Bank Naukri | Apply Online",[j for j in jobs if 'bank' in j['tags']]),
"company-jobs":("Company-wise Jobs — Infosys, TCS, Amazon | Apply Online",priv),
"2024-batch-jobs":("2024 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2024-batch' in j['tags']]),
"2025-batch-jobs":("2025 Batch Jobs — Off Campus Drives | Apply Online",[j for j in jobs if '2025-batch' in j['tags']]),
"admit-card":("Admit Card 2027 — Govt Exam Admit Card Download",govt),
"results":("Govt Exam Results 2027 — Sarkari Result",govt),
"answer-key":("Answer Key 2027 — Govt Exam Answer Key",govt),
"syllabus":("Govt Exam Syllabus 2027",govt)}
for slug,(title,js) in hubs.items():
    body=f"<p class=crumb><a href=\"/\">Home</a> &gt; {html.escape(title.split(chr(124))[0])}</p><h1>{html.escape(title.split('|')[0])}</h1><p>{len(js)} verified official sources. Har job ka apply link official site par jata hai.</p>"+("".join(card(j) for j in js) or "<p>Jald naye jobs add honge.</p>")
    urls.append(write(f"/{slug}/",page(title,title+" — HireVaala par sirf official link ke saath.",body,f"/{slug}/")))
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
    body=f"""<p><a href="/">Home</a> &gt; <a href="/{j['type']}-jobs/">{j['type'].title()} Jobs</a> &gt; {html.escape(j['company'])}</p>
<h1>{html.escape(j['company'])} — {html.escape(j['role'])}</h1><p class="meta">Verified ✓ {html.escape(j['verified'])} · Source: {html.escape(j['source'])}</p>
<table><tr><th>Company / Organisation</th><td>{html.escape(j['company'])}</td></tr><tr><th>Role</th><td>{html.escape(j['role'])}</td></tr>
<tr><th>Location</th><td>{html.escape(j['location'])}</td></tr><tr><th>Qualification</th><td>{html.escape(j['qualification'])}</td></tr>
<tr><th>Batch</th><td>{html.escape(j['batch'])}</td></tr><tr><th>Experience</th><td>{html.escape(j['experience'])}</td></tr>
<tr><th>Last Date</th><td>{html.escape(j['last_date']) if j['last_date'] else 'Official site par latest listing check karein'}</td></tr></table>
<p><a class="btn" href="{j['apply']}" rel="nofollow noopener" target="_blank">Official Site Par Apply Karo →</a></p>
<h2>Kaun apply kar sakta hai</h2><ul>{elig}{notfor}</ul>
<h2>Kaise apply karein</h2><ol><li>Upar wale official button par click karein.</li><li>Apni qualification/batch se match karti listing kholein.</li><li>Eligibility aur last date dhyaan se padhein.</li><li>Official site par hi form bharein aur receipt save karein.</li></ol>
<h2>Documents ready rakhein</h2><p>Resume, photo, signature, marksheets aur ID proof — exam form ke liye photo resize <a href="https://www.likepdf.in/">likepdf.in</a> par free hai.</p>
<div class="warn">⚠️ <b>Fake warning:</b> Koi job ke badle paise mange to mat do. HireVaala kabhi paise nahi leta. Apply sirf official link se karein.</div>
<h2>FAQ</h2>{faq}<h2>Related Jobs</h2>{rel}
<div class="sticky"><a class="btn alt" href="/">Sab Jobs</a><a class="btn" href="{j['apply']}" target="_blank" rel="nofollow noopener">Apply Karo →</a></div>"""
    urls.append(write(f"/jobs/{j['slug']}/",page(title,f"{j['company']} {j['role']} — {j['qualification']}, {j['location']}. Official apply link HireVaala par.",body,f"/jobs/{j['slug']}/",schema)))
trust={"about":("About HireVaala","HireVaala.in private fresher jobs aur sarkari naukri ki jaankari sirf official source se deta hai. Hum koi job guarantee nahi dete aur paise nahi lete."),
"contact":("Contact HireVaala","Galat jaankari mile to humein batayein. Email jald update hoga."),
"privacy-policy":("Privacy Policy","Hum aapka personal data bechte nahi hain. Site par ads ke liye cookies use ho sakti hain."),
"terms":("Terms of Use","HireVaala sirf jaankari deta hai. Apply official site par hota hai. Galat jaankari par hum sudhaar karenge, lekin final jaankari official notification hi hai."),
"disclaimer":("Disclaimer","HireVaala kisi sarkari vibhag ya company se juda nahi hai. Apply karne se pehle official notification zaroor padhein. Hum job ke badle paise nahi lete.")}
for slug,(t,txt) in trust.items():
    extra="<h2>Hum kya karte hain</h2><p>Roz private fresher, Hyderabad walkin aur sarkari jobs official source se check karke asaan bhasha me dete hain.</p><h2>Hum kya nahi karte</h2><p>Job guarantee nahi, paise nahi lete, fake vacancy nahi dalte.</p>" if slug=="about" else ""
    urls.append(write(f"/{slug}/",page(t+" | HireVaala",txt,f"<p class=crumb><a href=\"/\">Home</a> &gt; {t}</p><h1>{t}</h1><p>{txt}</p>{extra}",f"/{slug}/")))
logo_svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b2a5b"/><stop offset="1" stop-color="#0b5cad"/></linearGradient></defs><rect width="64" height="64" rx="14" fill="url(#g)"/><path d="M18 14v36M46 14v36M18 32h28" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M32 32l7 7 13-15" fill="none" stroke="#ffb703" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
open(os.path.join(OUT,"logo.svg"),"w").write(logo_svg)
today=datetime.date.today().isoformat()
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)+"\n</urlset>"
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print(f"Built {len(urls)} pages, {len(jobs)} jobs -> {OUT}")
