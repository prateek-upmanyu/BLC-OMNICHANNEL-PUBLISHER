# 📘 BLC Omnichannel Publisher - Understanding of Code

Yeh document poore codebase ka simple aur easy-to-understand breakdown hai. Isme explain kiya gaya hai ki kaunsi file kya kaam karti hai, automation kaise work karega, aur credentials safe kaise rahenge.

---

## 🎯 1. Active Channels & Isolation

Is repository me **Instagram** aur **X (Twitter)** ke dedicated publishing engines add kiye gaye hain jo Buffer ke through execute hote hain:
* **LinkedIn Repositories:** `LINKEDIN-AUTOMATION-BLC`, `LINKEDIN-STRATEGIES-BLC`, `LINKEDIN-TRIVIA-BLC` bilkul **100% untouched aur safe** hain.
* **Separated History Tracking:**
  * Instagram: `instagram_history.txt`
  * X (Twitter): `x_history.txt`
  * LinkedIn: Apne respective `history.txt` me track hota hai.
  * Kisi bhi platform me koi duplicate post ya history cross-conflict nahi hoga.

---

## 📂 2. Folder Aur Files Ka Structure

```text
BLC-OMNICHANNEL-PUBLISHER/
│
├── assets/
│   ├── template.jpg               # Official BLC LinkedIn Brand Card Template (737 x 1024)
│   ├── phones_clean.png           # Transparent hanging phones
│   └── blc_clean.png              # White BLC logo badge
│
├── .github/
│   └── workflows/
│       ├── daily_instagram.yml    # Runs Instagram Publisher at 6:30 PM IST (Manual for safety)
│       ├── daily_x.yml            # Runs X Publisher at 9:30 AM IST (Manual for safety)
│       └── daily_post.yml         # Omnichannel backup workflow
│
├── articles_database.py           # 125 Curated 3-Paragraph B2B Sales Articles
├── renderer.py                    # Dynamic BLC Playbook card image generator
├── publish_instagram.py           # Instagram publisher (6:30 PM IST, deep caption + card image)
├── publish_x.py                   # X / Twitter publisher (9:30 AM IST, <280 char tweet + card image)
├── instagram_history.txt          # Instagram posted history log
├── x_history.txt                  # X (Twitter) posted history log
├── requirements.txt               # Pillow and requests
└── understandingofcode.md         # Yeh complete guide document
```

---

## ⚙️ 3. Feature & Platform Optimization

### A. Instagram Publisher (`publish_instagram.py`)
- **Schedule:** **6:30 PM IST Daily** (Peak Evening Social Scroll).
- **Image:** Dynamic BLC Playbook Card (`rendered_instagram.jpg`) generated for that specific day's article.
- **Caption Optimization:**
  - First 120 characters me irresistible hook (jo mobile par '...more' se pehle dikhta hai).
  - 3 numbered bullet points explaining the core diagnosis & framework.
  - Actionable CTA pointing to *"Tap link in bio to download on Google Play Store"*.
  - 15 high-engagement B2B/Sales hashtags.
- **Buffer Service:** `instagram` (uses Buffer GraphQL API).

### B. X (Twitter) Publisher (`publish_x.py`)
- **Schedule:** **9:30 AM IST Daily** (Peak Morning B2B Commute & Strategy Window).
- **Image:** Dynamic BLC Playbook Card (`rendered_x.jpg`) attached to the tweet.
- **Tweet Optimization:**
  - High-dwell-time pattern interrupt hook.
  - Direct 1-line solution takeaway.
  - Direct clickable Google Play Store link (`https://play.google.com/store/apps/details?id=ristud.bulkleadscaller`).
  - Standard Account Compliant: Exactly **269/280 effective characters** (Twitter t.co URL counting rule applied).
- **Buffer Service:** `twitter` / `x` (uses Buffer GraphQL API).

---

## 🔒 4. Safety & Standby Mode
- **Zero Live Execution:** Abhi koi bhi post live execute nahi hui hai.
- **Dry-Run Testing:** Dono scripts `--dry-run` flag ke sath tested hain aur cleanly exit code 0 return karti hain.
- **GitHub Actions Trigger:** `workflow_dispatch` (Manual trigger) par configured hain taaki bina aapki permission ke background me execute na ho.
