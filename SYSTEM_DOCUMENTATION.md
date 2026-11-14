# 📱 Bulk Leads Caller (BLC) — Omnichannel Automation System Guide

> **Target App:** [Bulk Leads Caller on Google Play Store](https://play.google.com/store/apps/details?id=ristud.bulkleadscaller)  
> **Mission:** 100% Autonomous, zero-maintenance daily B2B content distribution across 7 social media and blogging platforms to drive organic app installs.

---

## 🌐 1. All Platform Profiles & Direct Links

Yahan aapke saare official business accounts aur unke direct public links diye gaye hain:

| # | Platform | Handle / Name | Official Profile URL |
| :---: | :--- | :--- | :--- |
| **1** | **X (Twitter)** | `@bulkleadscaller` | https://x.com/bulkleadscaller |
| **2** | **Instagram** | `@bulk.leads.caller` | https://instagram.com/bulk.leads.caller |
| **3** | **LinkedIn** | `bulk-leads-leads` | https://www.linkedin.com/company/121934837 |
| **4** | **Threads** | `@bulk.leads.caller` | https://www.threads.net/@bulk.leads.caller |
| **5** | **Dev.to** | `@bulk_leads_caller` | https://dev.to/bulk_leads_caller |
| **6** | **Pinterest** | `researchandinnovationstudios` | https://www.pinterest.com/researchandinnovationstudios |
| **7** | **Facebook Page** | *Connecting soon* | *Will appear under researchandinnovationstudios* |

---

## 🔑 2. Buffer Accounts & Email Mapping

Buffer ke Free Tier par maximum 3 channels allow hote hain, isliye humne **2 separate Buffer accounts** use karke total 6 channels ko free mein activate kiya hai:

```
┌────────────────────────────────────────────────────────┐
│  BUFFER ACCOUNT 1                                      │
│  Email: prateek.upmanyu@gmail.com                      │
│  Secret Name in GitHub: BUFFER_TOKEN                   │
├────────────────────────────────────────────────────────┤
│  1. Instagram Business  (@bulk.leads.caller)           │
│  2. X / Twitter Profile (@bulkleadscaller)             │
│  3. LinkedIn Company    (bulk-leads-leads)             │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│  BUFFER ACCOUNT 2                                      │
│  Email: researchandinnovationstudios@gmail.com         │
│  Secret Name in GitHub: BUFFER_TOKEN_2                 │
├────────────────────────────────────────────────────────┤
│  1. Threads Profile     (@bulk.leads.caller)           │
│  2. Pinterest Profile   (researchandinnovationstudios) │
│  3. Facebook Page       (Ready on standby)             │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│  DIRECT REST API (No Buffer Needed)                    │
│  Account: researchandinnovationstudios@gmail.com       │
│  Secret Name in GitHub: DEVTO_API_KEY                  │
├────────────────────────────────────────────────────────┤
│  1. Dev.to Tech Blog    (@bulk_leads_caller)           │
└────────────────────────────────────────────────────────┘
```

---

## ⏰ 3. Master 24-Hour Daily Posting Schedule

| Time (IST) | Platform | Target Account | Content Format | Trigger Engine |
| :--- | :--- | :--- | :--- | :--- |
| **09:30 AM** | **X (Twitter)** | `@bulkleadscaller` | Micro-punchy tweet (max 236 chars) + Visual Card + Store Link | cron-job `#8853647` |
| **11:30 AM** | **Dev.to** | `@bulk_leads_caller` | **100% Text-Only** deep-dive article + H3 headers + Store CTA | cron-job `#8858150` |
| **04:30 PM** | **Threads** | `@bulk.leads.caller` | Conversational 3-bullet breakdown + Visual Card + Store Link | cron-job `#8862585` |
| **06:30 PM** | **Instagram** | `@bulk.leads.caller` | Visual Card + 3-step structured caption + 15 targeted hashtags | cron-job `#8853648` |
| **06:35 PM** | **LinkedIn** | `bulk-leads-leads` | 3 rotating pillars (Strategy, Trivia, Quotes) *(100% Untouched)* | cron-jobs `#8514451`, `#8639176`, `#8514442` |
| **08:30 PM** | **Pinterest** | `researchandinnovationstudios` | 737x1024 Vertical Pin + Direct Outbound Store link | cron-job `#8862586` |

---

## 🛠️ 4. GitHub Repositories Structure (Total 4 Repos)

### Repo 1: `Rushikeshkhadke/BLC-OMNICHANNEL-PUBLISHER` (Main Omnichannel Engine)
Centralized repository jo 6 platforms ko handle karta hai:
* `publish_x.py` ➔ X Daily Publisher
* `publish_devto.py` ➔ Dev.to Text Publisher
* `publish_instagram.py` ➔ Instagram Visual Publisher
* `publish_threads.py` ➔ Threads Publisher
* `publish_pinterest.py` ➔ Pinterest Pin Publisher
* `publish_facebook.py` ➔ Facebook Page Publisher *(Standby)*
* `renderer.py` ➔ Official high-contrast BLC Card image generator
* `articles_database.py` ➔ 125 curated B2B sales articles (4.5 months runway)

### Repos 2, 3, 4: LinkedIn Dedicated Repositories *(100% Untouched)*
* `prateek-upmanyu/LINKEDIN-AUTOMATION-BLC`: Quotes & Visuals (Sun & Thu)
* `prateek-upmanyu/LINKEDIN-STRATEGIES-BLC`: Strategy & Tips (Mon, Wed, Fri)
* `prateek-upmanyu/LINKEDIN-TRIVIA-BLC`: Trivia & Sales Facts (Tue & Sat)

---

## 🎯 5. Platform-Wise Content & Conversion Rules

1. **X (Twitter):** Strict 280-char ceiling rule (max 236 chars used). Direct Play Store link with zero clutter. Attached card image with complete non-truncated sentence typography.
2. **Threads:** 500-char limit. `• Reality` ➔ `• Friction` ➔ `• Fix` format for fast conversational reading. Direct Play Store link.
3. **Instagram:** First 120 chars contain the hook (visible before user taps "...more"). Full coherent sentences across 3 numbered sections. "Link in bio" CTA + 15 niche B2B hashtags. Explicit Buffer metadata (`type: "post"`, `shouldShareToFeed: true`).
4. **Dev.to (Blogging & SEO):** **100% Text-Only Markdown** (No image clutter as requested). Clean headings, bold keywords, blockquote takeaway. Bottom feature box highlighting Bulk Leads Caller features with Google Play Store button.
5. **Pinterest (Search-Driven):** Native 3:4 vertical card (737x1024). Keyword-heavy title for Google Image search ranking. Outbound destination URL points directly to Google Play Store!
6. **Facebook Page:** Long-form relatable agency story detailing the financial cost of manual dialing.

---

## 🛡️ 6. Reliability & Safety Guarantees

* **Zero Duplication:** Har platform ki apni dedicated history file hai (`x_history.txt`, `instagram_history.txt`, `threads_history.txt`, `devto_history.txt`, `pinterest_history.txt`).
* **Zero Odd-Hour Posts:** GitHub ka internal delayed scheduler completely remove kar diya gaya hai. Ab runs **sirf aur sirf cron-job.org** se exact minutes par trigger hote hain.
* **Network Glitch Shield:** CDN image uploader mein automated 3-attempt retry loop with backoff laga hua hai taaki temporary server blips par post fail na ho.
* **100% Free Quotas:** Buffer (3+3 slots), cron-job.org (8/50 slots), aur GitHub Actions (<2% minutes used) sabhi 100% free-tier boundaries ke andar hain.
