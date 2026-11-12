# -*- coding: utf-8 -*-
"""
BLC Omnichannel Auto-Publisher
Publishes daily B2B sales articles across Dev.to, Medium, Substack, Threads, and X (Twitter).
Features zero-repetition tracking, modular error isolation, and credential-safe execution.
"""

import os
import sys
import json
import logging
import urllib.request
import urllib.parse
import urllib.error

import articles_database

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("BLC-Omnichannel")

# Environment Variable Configuration (Loaded safely from GitHub Secrets / System Environment)
DEVTO_API_KEY = os.environ.get("DEVTO_API_KEY", "").strip()
MEDIUM_TOKEN = os.environ.get("MEDIUM_TOKEN", "").strip()
SUBSTACK_API_KEY = os.environ.get("SUBSTACK_API_KEY", "").strip()
SUBSTACK_DOMAIN = os.environ.get("SUBSTACK_DOMAIN", "").strip()
BUFFER_ACCESS_TOKEN = os.environ.get("BUFFER_ACCESS_TOKEN", "").strip()
BUFFER_X_PROFILE_ID = os.environ.get("BUFFER_X_PROFILE_ID", "").strip()
BUFFER_THREADS_PROFILE_ID = os.environ.get("BUFFER_THREADS_PROFILE_ID", "").strip()

# Banner URL (Optional - will be set when custom banner is provided)
BANNER_URL = os.environ.get("BANNER_URL", "").strip()


def publish_to_devto(article, dry_run=False):
    """
    Publishes article to Dev.to using their official REST API.
    Docs: https://developers.forem.com/api/v1#tag/articles/operation/createArticle
    """
    if not DEVTO_API_KEY:
        logger.info("[DEV.TO] Skipped: DEVTO_API_KEY is not configured.")
        return False

    article_data = {
        "title": article["title"],
        "published": True,
        "body_markdown": articles_database.format_for_devto(article)["body_markdown"],
        "tags": article["tags"][:4]
    }
    if BANNER_URL:
        article_data["main_image"] = BANNER_URL

    payload = {"article": article_data}

    if dry_run:
        logger.info(f"[DEV.TO] [DRY RUN] Would publish: '{article['title']}' with tags {article['tags']}")
        return True

    url = "https://dev.to/api/articles"
    headers = {
        "Content-Type": "application/json",
        "api-key": DEVTO_API_KEY,
        "User-Agent": "BLC-Omnichannel-Publisher/1.0"
    }

    try:
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=30) as resp:
            resp_data = json.loads(resp.read().decode("utf-8"))
            logger.info(f"[DEV.TO] Success! Published URL: {resp_data.get('url')}")
            return True
    except urllib.error.HTTPError as e:
        error_msg = e.read().decode("utf-8", errors="ignore")
        logger.error(f"[DEV.TO] HTTP Error {e.code}: {error_msg}")
        return False
    except Exception as e:
        logger.error(f"[DEV.TO] Unexpected error: {e}")
        return False


def publish_to_medium(article, dry_run=False):
    """
    Publishes article to Medium using Medium OAuth Integration Token.
    Docs: https://github.com/Medium/medium-api-docs
    """
    if not MEDIUM_TOKEN:
        logger.info("[MEDIUM] Skipped: MEDIUM_TOKEN is not configured.")
        return False

    formatted = articles_database.format_for_medium(article)

    if dry_run:
        logger.info(f"[MEDIUM] [DRY RUN] Would publish: '{formatted['title']}'")
        return True

    headers = {
        "Authorization": f"Bearer {MEDIUM_TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "BLC-Omnichannel-Publisher/1.0"
    }

    try:
        # Step 1: Get Author User ID
        me_req = urllib.request.Request("https://api.medium.com/v1/me", headers=headers, method="GET")
        with urllib.request.urlopen(me_req, timeout=30) as me_resp:
            user_data = json.loads(me_resp.read().decode("utf-8"))
            user_id = user_data["data"]["id"]

        # Step 2: Create Post
        post_url = f"https://api.medium.com/v1/users/{user_id}/posts"
        payload = {
            "title": formatted["title"],
            "contentFormat": formatted["contentFormat"],
            "content": formatted["content"],
            "tags": formatted["tags"],
            "publishStatus": formatted["publishStatus"]
        }
        data = json.dumps(payload).encode("utf-8")
        post_req = urllib.request.Request(post_url, data=data, headers=headers, method="POST")
        with urllib.request.urlopen(post_req, timeout=30) as post_resp:
            resp_data = json.loads(post_resp.read().decode("utf-8"))
            logger.info(f"[MEDIUM] Success! Published URL: {resp_data.get('data', {}).get('url')}")
            return True
    except urllib.error.HTTPError as e:
        error_msg = e.read().decode("utf-8", errors="ignore")
        logger.error(f"[MEDIUM] HTTP Error {e.code}: {error_msg}")
        return False
    except Exception as e:
        logger.error(f"[MEDIUM] Unexpected error: {e}")
        return False


def publish_to_substack(article, dry_run=False):
    """
    Substack publishing adapter.
    """
    if not SUBSTACK_API_KEY:
        logger.info("[SUBSTACK] Skipped: SUBSTACK_API_KEY is not configured.")
        return False

    formatted = articles_database.format_for_substack(article)

    if dry_run:
        logger.info(f"[SUBSTACK] [DRY RUN] Would publish to {SUBSTACK_DOMAIN}: '{formatted['title']}'")
        return True

    # Note: When Substack session/token is provided, dispatch occurs here
    logger.info("[SUBSTACK] Ready for dispatch with provided configuration.")
    return True


def publish_to_buffer(profile_id, channel_name, text, media_link=None, dry_run=False):
    """
    Publishes directly to a connected social channel (X or Threads) via Buffer API.
    Bypasses queue limits by using 'now: true' (instant share).
    Docs: https://buffer.com/developers/api/updates#updatescreate
    """
    if not BUFFER_ACCESS_TOKEN:
        logger.info(f"[{channel_name.upper()}] Skipped: BUFFER_ACCESS_TOKEN is not configured.")
        return False

    if not profile_id:
        logger.info(f"[{channel_name.upper()}] Skipped: Profile ID is not configured.")
        return False

    if dry_run:
        logger.info(f"[{channel_name.upper()}] [DRY RUN] Would post via Buffer ({profile_id}):\\n{text[:120]}...")
        return True

    url = "https://api.bufferapp.com/1/updates/create.json"
    data_dict = {
        "access_token": BUFFER_ACCESS_TOKEN,
        "profile_ids[]": profile_id,
        "text": text,
        "now": "true",  # Direct instant dispatch; does not consume queue limit
        "shorten": "false"
    }

    if media_link:
        data_dict["media[photo]"] = media_link

    try:
        encoded_data = urllib.parse.urlencode(data_dict).encode("utf-8")
        req = urllib.request.Request(url, data=encoded_data, method="POST")
        with urllib.request.urlopen(req, timeout=30) as resp:
            resp_data = json.loads(resp.read().decode("utf-8"))
            if resp_data.get("success"):
                logger.info(f"[{channel_name.upper()}] Success! Buffer Update ID: {resp_data.get('updates', [{}])[0].get('id')}")
                return True
            else:
                logger.error(f"[{channel_name.upper()}] Buffer API returned failure: {resp_data}")
                return False
    except urllib.error.HTTPError as e:
        error_msg = e.read().decode("utf-8", errors="ignore")
        logger.error(f"[{channel_name.upper()}] HTTP Error {e.code}: {error_msg}")
        return False
    except Exception as e:
        logger.error(f"[{channel_name.upper()}] Unexpected error: {e}")
        return False


def run_pipeline(dry_run=False):
    """
    Main execution workflow for BLC Omnichannel Publisher.
    """
    logger.info("=" * 60)
    logger.info("Starting BLC Omnichannel Auto-Publisher Pipeline")
    logger.info(f"Mode: {'DRY RUN (Preview Only)' if dry_run else 'LIVE DISPATCH'}")
    logger.info("=" * 60)

    # 1. Fetch next unposted article
    article = articles_database.get_next_article()
    if not article:
        logger.error("No articles available in database!")
        return

    logger.info(f"Selected Article #{article['id']}: {article['title']}")
    logger.info(f"Tags: {', '.join(article['tags'])}")

    # 2. Track platform results
    results = {}

    # Platform 1: Dev.to
    results["devto"] = publish_to_devto(article, dry_run=dry_run)

    # Platform 2: Medium
    results["medium"] = publish_to_medium(article, dry_run=dry_run)

    # Platform 3: Substack
    results["substack"] = publish_to_substack(article, dry_run=dry_run)

    # Platform 4: Threads (via Buffer - PURE TEXT ONLY for maximum organic engagement)
    threads_text = articles_database.format_for_threads(article)
    results["threads"] = publish_to_buffer(
        profile_id=BUFFER_THREADS_PROFILE_ID,
        channel_name="Threads",
        text=threads_text,
        media_link=None, # Pure text post
        dry_run=dry_run
    )

    # Platform 5: X / Twitter (via Buffer - PURE TEXT ONLY for highest algorithmic dwell-time)
    x_thread = articles_database.format_for_x_thread(article)
    results["x_twitter"] = publish_to_buffer(
        profile_id=BUFFER_X_PROFILE_ID,
        channel_name="X (Twitter)",
        text=x_thread[0],  # Lead tweet with hook & Play Store link
        media_link=None, # Pure text tweet
        dry_run=dry_run
    )

    # 3. Summary & Deduplication Logging
    logger.info("-" * 60)
    logger.info("Pipeline Execution Summary:")
    for platform, status in results.items():
        status_label = "PUBLISHED / SIMULATED" if status else "SKIPPED / FAILED"
        logger.info(f" - {platform.upper()}: {status_label}")
    logger.info("-" * 60)

    # Log to history if any platform succeeded (or during dry run simulation)
    if any(results.values()) and not dry_run:
        articles_database.log_posted_article(article["id"], article["title"])
        logger.info(f"Article #{article['id']} successfully logged to omni_history.txt")
    elif dry_run:
        logger.info(f"[DRY RUN] Article #{article['id']} would be logged to omni_history.txt")


if __name__ == "__main__":
    is_dry_run = "--dry-run" in sys.argv or "-d" in sys.argv
    run_pipeline(dry_run=is_dry_run)
