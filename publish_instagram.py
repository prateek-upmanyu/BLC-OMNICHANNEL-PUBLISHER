# -*- coding: utf-8 -*-
"""
BLC Instagram Auto-Publisher (via Buffer)
High-Growth Optimized Content Strategy:
- Hook in the first 125 chars (above the "...more" fold)
- Structured whitespace, numbered frameworks, and conversational value
- Clear "Link in Bio" CTA for Android app installs
- Dynamic BLC card image generation
- Completely isolated history: instagram_history.txt
"""

import os
import sys
import time
import json
import logging
import requests
from datetime import datetime

import articles_database
from renderer import render_playbook_card

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("BLC-Instagram")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HISTORY_FILE = os.path.join(BASE_DIR, "instagram_history.txt")
BUFFER_TOKEN = (os.environ.get("BUFFER_TOKEN") or "").strip().strip('"').strip("'")
PLAY_STORE_URL = "https://play.google.com/store/apps/details?id=ristud.bulkleadscaller"
FREEIMAGE_API_KEY = "6d207e02198a847aa98d0a2a901485a5"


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
    now_iso = datetime.now().isoformat()
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"{article_id}|{title}|{now_iso}\n")


def get_next_article():
    posted_ids = get_posted_ids()
    for art in articles_database.ARTICLES:
        if art["id"] not in posted_ids:
            return art
    if articles_database.ARTICLES:
        return articles_database.ARTICLES[0]
    return None


import re

def get_clean_snippet(text, max_len=135):
    """Extract complete sentences or clean word-boundary snippets without awkward mid-word chops."""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    res = ""
    for s in sentences:
        if len((res + " " + s).strip()) <= max_len:
            res = (res + " " + s).strip()
        else:
            break
    if not res:
        words = text.split()
        cur = ""
        for w in words:
            if len((cur + " " + w).strip()) <= max_len - 3:
                cur = (cur + " " + w).strip()
            else:
                break
        res = cur + "..."
    return res


def get_clean_sentences(text, max_chars=340):
    """Extract full sentences up to max_chars for Instagram caption blocks."""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    res = ""
    for s in sentences:
        if len((res + " " + s).strip()) <= max_chars:
            res = (res + " " + s).strip()
        else:
            break
    if not res:
        words = text.split()
        cur = ""
        for w in words:
            if len((cur + " " + w).strip()) <= max_chars - 3:
                cur = (cur + " " + w).strip()
            else:
                break
        res = cur + "..."
    return res


def format_instagram_caption(article):
    p1 = get_clean_sentences(article["paragraphs"][0], 340)
    p2 = get_clean_sentences(article["paragraphs"][1], 340)
    p3 = get_clean_sentences(article["paragraphs"][2], 340)

    # High-Growth Instagram Format:
    # 1. Opening Hook line (visible before '...more')
    # 2. Problem & Diagnosis
    # 3. Tactical Solution Framework
    # 4. Conversion CTA to Bio Link
    # 5. Targeted B2B hashtags
    caption = f"""{article['title']} 📲👇

Most outbound calling teams lose high-value deals before placing a single call due to hidden workflow friction. Here is the operational breakdown:

1️⃣ THE REALITY:
{p1}

2️⃣ THE BOTTLENECK:
{p2}

3️⃣ THE HIGH-VELOCITY FIX:
{p3}

---
💡 KEY TAKEAWAY:
Speed-to-lead and zero audio latency win deals. Eliminate manual dialing friction and stop copy-pasting numbers from spreadsheet tabs.

📲 Download Bulk Leads Caller free on Android:
👉 Tap the link in our bio to install free from Google Play Store!

.
.
#b2bsales #coldcalling #salesreps #leadgeneration #outboundsales #salesdevelopment #dialerapp #bulkleadscaller #speedtolead #salesstrategy #salesgrowth #salesproductivity #startupsales #telephony #insidesales
"""
    return caption.strip()


def upload_image_to_cdn(image_path, retries=2):
    ua_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    for attempt in range(1, retries + 1):
        # Provider 1: Catbox.moe
        try:
            with open(image_path, "rb") as f:
                r_cat = requests.post(
                    "https://catbox.moe/user/api.php",
                    data={"reqtype": "fileupload"},
                    files={"fileToUpload": (os.path.basename(image_path), f, "image/jpeg")},
                    headers=ua_headers,
                    timeout=(10.0, 30.0)
                )
                if r_cat.status_code == 200 and r_cat.text.strip().startswith("http"):
                    image_url = r_cat.text.strip()
                    logger.info(f"CDN Upload success (Catbox, attempt {attempt}): {image_url}")
                    return image_url
                else:
                    logger.warning(f"Catbox attempt {attempt} returned {r_cat.status_code}: {r_cat.text[:100]}")
        except Exception as e:
            logger.warning(f"Catbox attempt {attempt} exception: {e}")

        # Provider 2: Uguu.se
        try:
            with open(image_path, "rb") as f:
                r_uguu = requests.post(
                    "https://uguu.se/upload",
                    files={"files[]": (os.path.basename(image_path), f, "image/jpeg")},
                    headers=ua_headers,
                    timeout=(10.0, 30.0)
                )
                if r_uguu.status_code == 200:
                    data = r_uguu.json()
                    files = data.get("files", [])
                    if files and files[0].get("url"):
                        image_url = files[0]["url"]
                        logger.info(f"CDN Upload success (Uguu, attempt {attempt}): {image_url}")
                        return image_url
                else:
                    logger.warning(f"Uguu attempt {attempt} returned {r_uguu.status_code}: {r_uguu.text[:100]}")
        except Exception as e:
            logger.warning(f"Uguu attempt {attempt} exception: {e}")

        # Provider 3: FreeImage.host
        try:
            with open(image_path, "rb") as f:
                r_free = requests.post(
                    "https://freeimage.host/api/1/upload",
                    data={"key": FREEIMAGE_API_KEY, "action": "upload"},
                    files={"source": (os.path.basename(image_path), f, "image/jpeg")},
                    headers=ua_headers,
                    timeout=(10.0, 30.0)
                )
                if r_free.status_code == 200:
                    image_url = r_free.json().get("image", {}).get("url")
                    if image_url:
                        logger.info(f"CDN Upload success (FreeImage, attempt {attempt}): {image_url}")
                        return image_url
                else:
                    logger.warning(f"FreeImage attempt {attempt} returned {r_free.status_code}: {r_free.text[:100]}")
        except Exception as e:
            logger.warning(f"FreeImage attempt {attempt} exception: {e}")

        if attempt < retries:
            time.sleep(2 * attempt)

    raise RuntimeError("Failed to upload image to any public CDN after all attempts and fallbacks.")


def post_to_buffer_instagram(token, caption, image_url, dry_run=False):
    if dry_run or not token:
        logger.info("[INSTAGRAM] [DRY RUN / SIMULATION MODE] (NO LIVE POST SENT)")
        logger.info(f"[INSTAGRAM] Target Channel: Instagram Business Profile")
        logger.info(f"[INSTAGRAM] Attached Image: {image_url}")
        logger.info(f"[INSTAGRAM] Caption Characters: {len(caption)}")
        return "dry_run_success"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    url = "https://api.buffer.com"

    # Step 1: Query Organization
    q_org = {"query": "query { account { organizations { id name } } }"}
    r_org = requests.post(url, headers=headers, json=q_org, timeout=10.0)
    org_data = r_org.json()
    orgs = org_data.get("data", {}).get("account", {}).get("organizations", [])
    if not orgs:
        raise RuntimeError("No organizations found in Buffer account.")
    org_id = orgs[0]["id"]

    # Step 2: Query Channels for Instagram
    q_chan = {
        "query": "query GetChannels($input: ChannelsInput!) { channels(input: $input) { id name service type } }",
        "variables": {"input": {"organizationId": org_id}}
    }
    r_chan = requests.post(url, headers=headers, json=q_chan, timeout=10.0)
    channels = r_chan.json().get("data", {}).get("channels", [])
    
    target_channel = None
    for c in channels:
        if c.get("service") == "instagram":
            target_channel = c
            break

    if not target_channel:
        raise RuntimeError("No connected Instagram channel found in Buffer.")

    channel_id = target_channel["id"]
    logger.info(f"Targeting Buffer Instagram channel: '{target_channel['name']}' (ID: {channel_id})")

    # Step 3: Create Post via Buffer GraphQL API
    mutation = """
    mutation CreatePost($input: CreatePostInput!) {
      createPost(input: $input) {
        ... on PostActionSuccess {
          post {
            id
            status
          }
        }
        ... on InvalidInputError { message }
        ... on UnexpectedError { message }
        ... on RestProxyError { message }
      }
    }
    """
    variables = {
        "input": {
            "channelId": channel_id,
            "text": caption,
            "mode": "shareNow",
            "schedulingType": "automatic",
            "assets": [
                {
                    "image": {
                        "url": image_url
                    }
                }
            ],
            "metadata": {
                "instagram": {
                    "type": "post",
                    "shouldShareToFeed": True
                }
            }
        }
    }

    res = requests.post(url, headers=headers, json={"query": mutation, "variables": variables}, timeout=15.0)
    res_data = res.json()
    create_res = res_data.get("data", {}).get("createPost", {})
    if "post" in create_res:
        post_id = create_res["post"]["id"]
        logger.info(f"[INSTAGRAM] Success! Buffer Post ID: {post_id}")
        return post_id
    else:
        raise RuntimeError(f"Buffer Instagram post failed: {create_res}")


def main():
    is_dry_run = "--dry-run" in sys.argv or "-d" in sys.argv or not BUFFER_TOKEN
    logger.info("=" * 60)
    logger.info("Starting BLC Instagram Publisher")
    logger.info(f"Mode: {'DRY RUN (Preview Only - No Live Post)' if is_dry_run else 'LIVE DISPATCH'}")
    logger.info(f"Target Schedule: 6:30 PM IST Daily")
    logger.info(f"History File: {HISTORY_FILE}")
    logger.info("=" * 60)

    article = get_next_article()
    if not article:
        logger.error("No articles found in database!")
        return

    logger.info(f"Selected Article #{article['id']}: {article['title']}")

    # Render card
    out_image = os.path.join(BASE_DIR, "rendered_instagram.jpg")
    p1 = article["paragraphs"][0]
    p3 = article["paragraphs"][2]
    
    body_short = get_clean_snippet(p1, 135)
    takeaway_short = "KEY TAKEAWAY: " + get_clean_snippet(p3, 105)

    render_playbook_card(
        badge_text=f"B2B SALES PLAYBOOK #{article['id']}",
        title_text=article["title"][:45],
        body_text=body_short,
        takeaway_text=takeaway_short,
        output_path=out_image
    )
    logger.info(f"Instagram card rendered successfully to: {out_image}")

    caption = format_instagram_caption(article)

    if is_dry_run:
        post_to_buffer_instagram(BUFFER_TOKEN, caption, "https://example.com/rendered_instagram.jpg", dry_run=True)
        logger.info(f"[DRY RUN COMPLETE] Article #{article['id']} tested successfully. No live post sent.")
    else:
        cdn_url = upload_image_to_cdn(out_image)
        post_to_buffer_instagram(BUFFER_TOKEN, caption, cdn_url, dry_run=False)
        log_posted_article(article["id"], article["title"])
        logger.info(f"Article #{article['id']} logged to instagram_history.txt successfully.")


if __name__ == "__main__":
    main()
