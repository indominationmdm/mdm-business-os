# MDM Business OS: participant guide

Step by step: install, setup, roz ka kaam, aur har module aur agent ko bulane ka prompt.

**Animated mein samajhna hai?** Scroll karke poora raasta dekhiye: [The Path of Automation](https://claude.ai/artifact/88owZEUoFQMdXjtu5uts2U)

## 1. Ye kya hai

MDM Business OS ek plugin hai jo Claude Code ko aapki business team bana deta hai. Ek CEO, 5 Heads, 8 MDM modules aur 23 agents aapke **Business HQ folder** se padhkar kaam karte hain.

- **CEO** har chat mein pehle aata hai. Wo MDM ka raasta (MDM Path) chalata hai, har kaam ke baad khud batata hai ki agla kaam kya hai, aur sahi agent ko kaam deta hai. Aapko kisi agent ka naam ya command yaad nahi rakhni.
- **Modules** (2 se 9) MDM class ka method hain: market, ICP, offer, goal, funnel, message, collateral, event.
- **Agents** (A1 se A23) asli kaam karte hain: website, ads, Instagram, video, software, webinar funnel.
- Aap sirf Hinglish mein likhte hain. Approval aap dete hain, kaam team karti hai.

## 2. Shuru karne se pehle

- Computer (Mac ya Windows) par **VS Code** install ho.
- VS Code mein **Claude Code** extension install ho, aur aapke claude.ai account se sign-in ho. VS Code aur Claude Code dono **updated** rakhein (naya version zaroori hai).
- Business ki basic cheezein paas rakhein: website link, Instagram link, products aur prices, 2-3 best customers ke naam.
- Logo, photos aur videos ek folder mein rakhein. Baad mein ye HQ folder ke `06 Assets` mein jayenge.

## 3. Install (sirf ek baar)

**VS Code mein:**

1. VS Code kholein, Claude Code chat kholein.
2. Chat mein sirf ye likh kar Enter dabayein: `/plugin`
3. Plugins wali window khulegi. **Marketplaces** tab → box mein likhein `indominationmdm/mdm-business-os` → **Add**.
4. **Plugins** tab → **mdm-business-os** → **Install for you** (Available in all your projects). Peela warning har plugin par aata hai; is plugin mein sirf likhi hui instructions hain, koi program nahi.
5. VS Code reload karein: `Cmd+Shift+P` (Windows: `Ctrl+Shift+P`) → **Developer: Reload Window**.
6. **Updates:** `/plugin` → Marketplaces → `in-domination` ke saamne ↻ (refresh). Wahan auto-update ka option ho to on kar dein.

**Terminal mein** (sirf jo terminal use karte hain): `/plugin marketplace add indominationmdm/mdm-business-os`, phir `/plugin install mdm-business-os@in-domination`. VS Code ki chat mein ye do lines nahi chalti; wahan upar wala tareeka.

Pehle zip se MDM skills daale the? Claude ko likhein: "purane MDM skill folders Bin mein daal do", taaki har skill ek hi baar rahe.

## 4. Pehla din: Business setup

Install ke baad pehli chat mein kuch bhi likhiye ("shuru karo", "mera business setup karo", ya jo kaam chahiye). **CEO khud aayega** aur sabse pehle business setup karayega, kyunki iske bina koi agent sahi kaam nahi karega.

1. Likhein: **"mera business setup karo"** (ya bas "shuru karo")
2. Claude online research karega aur aapse 3-3 sawaal poochhega. Seedhe jawab dein, "pata nahi" bhi chalega.
3. Ye 5 chhoti sittings mein hota hai. Har sitting nayi chat mein. Agli baar likhein: **"business setup continue karo"**
4. Aakhir mein aapke computer par **"<Business Name> HQ"** folder banega. Saare agents isi se padhte hain.
5. Setup ke baad CEO khud poochhega: "Ab sabse profitable market dhoondhein? Shuru karun?" Bas **haan** likhiye.

| Kab | Kya likhein |
| --- | --- |
| Kuch badla (price, product) | business setup update karo |
| Naye documents ya photos HQ ke Inbox mein daale | inbox check karo |

## 5. MDM Path: CEO aapko is raaste par chalata hai

Business setup → Profit Market Discovery (pehle sahi business aur vertical, phir usme sabse achha customer segment) → Ideal Customer Profile → Pricing aur Offer → Goals → Marketing Funnel → Messages → Collaterals → Events → phir wo agents jo funnel ne chune (website, ads, Instagram, WhatsApp, CRM...).

- Har kaam ke baad CEO batata hai kya poora hua, agla kaam kya hai aur kyun, aur poochta hai **"Shuru karun?"**. Aap bas **haan** ya **baad mein** likhiye.
- Raaste se pehle koi kaam maangenge (jaise ICP se pehle Instagram), to CEO ek baar batayega ki kya kamzor rahega. Aap phir bhi kahenge to wo kaam karega.
- Drive, Gmail, Canva jaise tools CEO tabhi jodne ko kahega jab kisi kaam ko unki zaroorat hogi.
- Kai kaam ek saath (jaise hafte ke Instagram, LinkedIn aur design) CEO background mein karwa ke ek jagah report deta hai. Post karna, bhejna aur paisa hamesha aapki "haan" ke baad.

## 6. Roz ka tareeka: CEO se shuru

1. VS Code mein apna **HQ folder** kholein (File → Open Folder), nayi chat kholein aur likhein: **"shuru karo"** ya **"aaj kya karna hai"**
2. CEO batayega aaj ka ek sabse zaroori kaam (ya raaste ka agla step), aur sahi agent ko bulayega. Aap bas "haan" likhiye.
3. Adhoora kaam aage badhane ke liye: **"<kaam ka naam> continue karo"** (jaise "video continue karo", "website continue karo").
4. Kaam khatam hone par Claude HQ folder aur dashboard update karta hai.

| Ye chahiye | Ye likhein |
| --- | --- |
| Aaj ka kaam | aaj kya karna hai |
| Aage kya | next kya |
| Pending list | to-do dikhao |
| Aapke decisions baaki | faisle dikhao |
| Saare agents | meri team dikhao |
| Sab ek page par | dashboard dikhao |
| Hafte ki report | weekly report |
| Tools jodne hain (Drive, Gmail, Canva) | connect karo |
| Samajh na aaye | help |

## 7. MDM Modules: kab aur kya likhein

CEO modules ko isi order mein khud chalata hai: 2 se 9. Har module pichhle module ka result padhta hai. Seedha kisi module par jaana ho to ye prompt likhein:

| Module | Kab use karein | Prompt likhein |
| --- | --- | --- |
| 02 Profit Market Discovery | Kis customer group pe focus karein | kis customer pe focus karun |
| 03 Ideal Customer Profiling | Best customer ki poori profile | ICP banao |
| 04 Pricing and Offer | Price aur no-brainer offer | pricing karo |
| 05 Goal Setting | Saal ka target aur breakdown | goal setting karo |
| 06 Marketing Funnel Architect | Customer kahan se aayenge, kaunsa channel | funnel banao |
| 07 Marketing Messages | Ad copy, message, script | marketing message banao |
| 08 Marketing Collaterals | Brochure, company profile, case study | collateral banao |
| 09 One-to-Many Selling | Event, seminar, webinar ka plan | webinar karna hai |

Head se poochhna ho to: "strategy head", "marketing head", "ads head", "sales head", "operations head".

## 8. Agents: kisko kaise bulayein

Prompt mein agent ka kaam likhein, naam yaad rakhne ki zaroorat nahi. Pakka us agent ko bulana ho to number likhein, jaise "A21 se video edit karo".

| Agent | Kya karta hai | Prompt likhein |
| --- | --- | --- |
| A1 Website | Website, landing page, audit | website banao |
| A2 Meta Ads | Facebook, Instagram ads | Meta ads chalao |
| A3 Instagram | Profile, reels, carousel, bio | Instagram sambhalo |
| A4 Offer & Pricing | Festive, launch, combo offer | Diwali offer banao |
| A5 Event | Offline/online event ka poora plan | event plan banao |
| A6 LinkedIn | Profile, posts, outreach | LinkedIn sambhalo |
| A7 100Cr Pitch | Webinar ka pitch script aur PPT | webinar ki PPT banao |
| A8 Shikaar | Purane customers se business, bina ad kharch | shikaar shuru karo |
| A9 Market & ICP | Naya product, naya shehar, ICP refresh | ICP update karo |
| A10 YouTube | Channel, script, title, Shorts | YouTube sambhalo |
| A11 GMB | Google Business profile, reviews | Google Business profile banao |
| A12 Creative Head | Design system, posts, banners | creative banao |
| A13 Sales CRM | Leads, follow-up, sales review | aaj kise follow-up karna hai |
| A14 WhatsApp | Interakt, broadcast, bot | WhatsApp setup karo |
| A15 Tech Setup | Domain, hosting, business email | domain lena hai |
| A16 Payments | Razorpay, payment page, link | payment page banao |
| A17 Posting | Posts schedule karna | is hafte ke post lagao |
| A18 Ad Creative | Ad ke concepts aur angles | ad creative banao |
| A19 Google Ads | Search, PMax, YouTube ads | Google ads chalao |
| A20 SEO/AEO | Google ranking, blog, Search Console | SEO karo |
| A21 Video | Raw video se final reel/video | video edit karo |
| A22 Software | App, tool, form jo data save kare | app banao |
| A23 Webinar Funnel | Webinar ka poora funnel, reminders, follow-up | webinar funnel banao |

Koi bhi adhoora kaam: **"<kaam> continue karo"**, jaise "shikaar continue karo", "app continue karo", "funnel continue karo".

## 9. Achha prompt kaise likhein: 5 rules

1. **Ek baar mein ek kaam.** "Website banao" alag, "ads chalao" alag.
2. **Goal batayein.** "Diwali offer banao, 50 naye orders chahiye."
3. **Jo hai wo de dein.** Photo, video, link ya purana document chat mein daalein ya HQ ke Inbox mein.
4. **Reference dein.** "Is jaisa chahiye" ke saath ek link ya screenshot, aur ek line ki usme kya pasand hai.
5. **Agle din "continue karo" likhein.** Naya kaam shuru mat karein, agent wahin se uthata hai.

Jawab samajh na aaye to likhein: "aasaan bhasha mein samjhao".

## 10. Claude kya nahi karega, aur aapka kaam

**Claude khud kabhi nahi karega:**

- Post karna, message ya email bhejna, ad live karna
- Paise kharch karna ya payment lena
- Password, OTP ya card number type karna
- Aapki file delete karna (sirf Bin mein daalta hai, aapki "haan" ke baad)
- Jhoothe reviews, testimonials ya fake offer likhna

**Aapka kaam:**

- Har bade step par approval dena. Agent exact shabd batayega, jaise **"Approved: rough cut V03"** ya **"Approved: go live"**.
- Login, password aur OTP khud daalna.
- Margin aur revenue jaise private numbers sirf PRIVATE files mein rakhna. Inhe kisi se share na karein.
