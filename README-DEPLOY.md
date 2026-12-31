# HireVaala.in MVP — Deploy Guide

## Kya bana hai
- Modern mobile-first static site (fast, koi database nahi)
- Home + search + chips, Private/Govt/Fresher/Hyderabad/Walkin/WFH pages
- Qualification hubs: 10th/12th/ITI/Diploma/Graduate/B.Tech, 2026 batch
- Admit Card / Results / Answer Key / Syllabus pages
- Har job ka apna page: quick facts, eligibility, kaun apply na kare, apply steps, documents, fake warning, FAQ, related jobs, sticky Apply bar
- SEO: title formula, meta, canonical, OG, JobPosting schema (Google for Jobs), sitemap.xml, robots.txt
- Trust pages: About, Contact, Privacy, Disclaimer ("hum paise nahi lete")
- 8 sample listings — sab official portal (Infosys, TCS, Amazon, SSC, IBPS, RRB, UPSC, NCS). Koi fake vacancy/last date nahi; latest openings official site par check karne ko kaha gaya hai.

## Roz naye jobs kaise add karein
1. `data/jobs.json` me ek entry jodein (official source se verify karke: company, role, location, qualification, batch, last_date, apply link).
2. `python3 build.py` chalao — saare pages + sitemap auto ban jayenge.
3. Deploy (neeche) — bas.

## Deploy (Render, likepdf jaisa)
1. Is folder ko GitHub repo me push karo.
2. Render → New Static Site → repo chuno. `render.yaml` auto padh lega (build: `python3 build.py`, publish: `./site`).
3. Render Settings → Custom Domain → `hirevaala.in` aur `www.hirevaala.in` jodo.
4. GoDaddy DNS me Render ke diye records lagao (A record apex ke liye, CNAME www ke liye — Render screen par exact values milengi).
5. HTTPS auto lagega. Phir Google Search Console me domain verify karke `https://hirevaala.in/sitemap.xml` submit karo.

## Dhyaan dein
- Domain abhi "on hold" status me tha (31 Dec check) — GoDaddy email verification complete karna pad sakta hai, warna site nahi khulegi.
- WhatsApp Channel link home par jodna baaki hai (channel banne ke baad build.py me link lagao).
- AdSense abhi nahi — pehle content + traffic, phir apply. Koi guarantee nahi.
