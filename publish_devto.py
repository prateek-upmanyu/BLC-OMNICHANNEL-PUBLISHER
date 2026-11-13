# -*- coding: utf-8 -*-
"""
BLC Dev.to Auto-Publisher
Formats and publishes clean, text-only B2B sales articles to Dev.to.
- Pure clean Markdown (No cover image as requested)
- Structured headers, bullet points, and key takeaway callout
- Direct Google Play Store CTA for Bulk Leads Caller
- Dedicated isolated history: devto_history.txt
"""

import os
import sys
import json
import logging
import requests
from datetime import datetime

import articles_database

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("BLC-DevTo")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "devto_history.txt")
DEVTO_API_KEY = (os.environ.get("DEVTO_API_KEY") or "").strip().strip('"').strip("'")
PLAY_STORE_URL = "https://play.google.com/store/apps/details?id=ristud.bulkleadscaller"


def get_posted_ids():
    if not os.path.exists(HISTORY_FILE):
        return set()
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    posted = set()
    for line in lines:
        parts = line.strip().split("|")
        if parts and parts[0].isdigit():
            posted.add(int(parts[0]))
    return posted


def log_posted_article(article_id, title):
    timestamp = datetime.now().isoformat()
    entry = f"{article_id}|{title}|{timestamp}\n"
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(entry)
    logger.info(f"Article #{article_id} logged to {HISTORY_FILE}")


def get_next_article():
    posted_ids = get_posted_ids()
    for article in articles_database.ARTICLES:
        if article["id"] not in posted_ids:
            return article
    return None


def format_devto_markdown(article):
    p1 = article["paragraphs"][0]
    p2 = article["paragraphs"][1]
    p3 = article["paragraphs"][2]

    # Clean text-only Markdown body
    body = f"""Most sales professionals and outbound callers operate under common industry assumptions that quietly kill conversion rates. Today's deep-dive addresses one of the most critical bottlenecks in B2B calling.

---

### The Reality & Breakdown

{p1}

---

### The Operational Bottleneck

{p2}

---

### The High-Velocity Solution

{p3}

---

> 💡 **Core Strategy Takeaway:** Speed and low latency are conversion multipliers in sales. Every manual copy-paste action between lead capture and call initiation reduces pipeline velocity. Optimize the outreach path for zero friction.

---

### 📲 Optimize Your Outbound Calling with Bulk Leads Caller

Are you or your sales reps still manually typing phone numbers from Excel sheets and CRM exports?

**Bulk Leads Caller (BLC)** transforms your outbound workflow:
* ⚡ **Instant Excel/CSV Dialing:** Load 1,000+ leads and start continuous calling with zero manual typing.
* 📞 **Native SIM Calling:** Maximize pickup rates by dialing through your actual carrier SIM without flagged VOIP spam tags.
* 📝 **Automated Disposition Notes:** Record call outcomes, tag follow-ups, and organize lead lists directly from your phone.

👉 **[Download Bulk Leads Caller Free on Google Play Store]({PLAY_STORE_URL})**
"""
    return body.strip()


def post_to_devto(api_key, article, dry_run=False):
    title = article["title"]
    body_md = format_devto_markdown(article)
    tags = ["sales", "productivity", "android", "business"]

    if dry_run:
        logger.info("[DEV.TO] [DRY RUN / SIMULATION MODE] (NO LIVE POST SENT)")
        logger.info(f"[DEV.TO] Title: {title}")
        logger.info(f"[DEV.TO] Tags: {tags}")
        logger.info(f"[DEV.TO] Body Length: {len(body_md)} chars")
        return "dry_run_success"

    headers = {
        "api-key": api_key,
        "Content-Type": "application/json",
        "User-Agent": "BLC-DevTo-Publisher/1.0"
    }

    payload = {
        "article": {
            "title": title,
            "published": True,
            "body_markdown": body_md,
            "tags": tags
        }
    }

    url = "https://dev.to/api/articles"
    res = requests.post(url, headers=headers, json=payload, timeout=15.0)
    
    if res.status_code in [200, 201]:
        data = res.json()
        post_url = data.get("url")
        post_id = data.get("id")
        logger.info(f"[DEV.TO] Success! Article published live. ID: {post_id}")
        logger.info(f"[DEV.TO] Live URL: {post_url}")
        return post_url
    else:
        raise RuntimeError(f"Dev.to post failed with status {res.status_code}: {res.text}")


def main():
    is_dry_run = "--dry-run" in sys.argv or "-d" in sys.argv or not DEVTO_API_KEY
    logger.info("=" * 60)
    logger.info("Starting BLC Dev.to Publisher")
    logger.info(f"Mode: {'DRY RUN (Preview Only)' if is_dry_run else 'LIVE DISPATCH'}")
    logger.info(f"Schedule: 11:30 AM IST Daily (Text-Only Format)")
    logger.info(f"History File: {HISTORY_FILE}")
    logger.info("=" * 60)

    article = get_next_article()
    if not article:
        logger.error("No unposted articles found in database!")
        return

    logger.info(f"Selected Article #{article['id']}: {article['title']}")

    if is_dry_run:
        post_to_devto(DEVTO_API_KEY, article, dry_run=True)
    else:
        post_to_devto(DEVTO_API_KEY, article, dry_run=False)
        log_posted_article(article["id"], article["title"])


if __name__ == "__main__":
    main()
