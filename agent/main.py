"""
Claude Social Media Content Agent — Entry Point

Usage:
  python -m agent.main generate [--topic "..."] [--pillar proof|education|perspective|behind_the_scenes]
  python -m agent.main preview
  python -m agent.main send
  python -m agent.main generate --send   (generate + send to Make.com in one step)
"""

import sys
import os

# Force UTF-8 output so special characters (arrows, em-dashes) display on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import sys
import json
import argparse
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

QUEUE_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "posts_queue.json")
HISTORY_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "posts_history.json")

DEFAULT_TOPIC = "client reporting automation — how agencies save hours every week"
DEFAULT_PILLAR = "proof"


def load_queue() -> list[dict]:
    with open(QUEUE_PATH, "r") as f:
        return json.load(f)


def save_queue(posts: list[dict]) -> None:
    with open(QUEUE_PATH, "w") as f:
        json.dump(posts, f, indent=2)


def load_history() -> list[dict]:
    with open(HISTORY_PATH, "r") as f:
        return json.load(f)


def save_history(history: list[dict]) -> None:
    with open(HISTORY_PATH, "w") as f:
        json.dump(history, f, indent=2)


def cmd_generate(args) -> None:
    from agent.content_agent import SocialContentAgent
    from agent.image_generator import generate_images_for_batch

    topic = args.topic or DEFAULT_TOPIC
    pillar = args.pillar or DEFAULT_PILLAR

    print(f"\nGenerating weekly batch...")
    print(f"  Topic:  {topic}")
    print(f"  Pillar: {pillar}\n")

    agent = SocialContentAgent()
    posts = agent.generate_weekly_batch(topic, pillar)
    print(f"\n  Generated {len(posts)} posts.\n")

    print("Generating images...")
    posts = generate_images_for_batch(posts)

    queue = load_queue()
    queue.extend(posts)
    save_queue(queue)
    print(f"\nSaved to queue. Total pending: {len(queue)}\n")

    _preview_posts(posts)

    if args.send or os.environ.get("AUTO_PUBLISH", "false").lower() == "true":
        cmd_send_posts(posts)


def cmd_preview(args) -> None:
    queue = load_queue()
    pending = [p for p in queue if p["status"] == "pending_approval"]

    if not pending:
        print("\nNo posts pending approval.\n")
        return

    print(f"\n{len(pending)} post(s) pending approval:\n")
    _preview_posts(pending)


def _preview_posts(posts: list[dict]) -> None:
    for post in posts:
        platform = post["platform"].upper()
        content = post["content"]
        print(f"{'='*60}")
        print(f"  PLATFORM: {platform}  |  PILLAR: {post.get('pillar', '—')}")
        print(f"  STATUS:   {post['status']}")
        print(f"  ID:       {post['id']}")
        print()

        if platform == "LINKEDIN":
            print(f"  HOOK:\n  {content.get('hook', '')}\n")
            print(f"  BODY:\n  {content.get('body', '').replace(chr(10), chr(10)+'  ')}\n")
            print(f"  CTA:  {content.get('cta', '')}")
            print(f"  TAGS: {' '.join(content.get('hashtags', []))}")
        elif platform == "FACEBOOK":
            print(f"  HEADLINE:\n  {content.get('headline', '')}\n")
            print(f"  BODY:\n  {content.get('body', '').replace(chr(10), chr(10)+'  ')}\n")
            print(f"  CTA:  {content.get('cta', '')}")
        elif platform == "INSTAGRAM":
            print(f"  CAPTION:\n  {content.get('caption', '')}\n")
            print(f"  FULL:\n  {content.get('full_caption', '').replace(chr(10), chr(10)+'  ')}\n")
            print(f"  TAGS: {' '.join(content.get('hashtags', [])[:5])}... ({len(content.get('hashtags', []))} total)")

        if post.get("image_url"):
            print(f"  IMAGE: {post['image_url'][:70]}...")

        print()


def cmd_send(args) -> None:
    queue = load_queue()
    pending = [p for p in queue if p["status"] == "pending_approval"]

    if not pending:
        print("\nNo pending posts to send.\n")
        return

    cmd_send_posts(pending)


def cmd_send_posts(posts: list[dict]) -> None:
    webhook_url = os.environ.get("MAKE_INBOUND_WEBHOOK_URL")

    if not webhook_url:
        print("\n[send] MAKE_INBOUND_WEBHOOK_URL not set. Skipping webhook send.\n")
        return

    auto_publish = os.environ.get("AUTO_PUBLISH", "false").lower() == "true"
    target_url = os.environ.get("MAKE_PUBLISH_WEBHOOK_URL") if auto_publish else webhook_url

    payload = {
        "batch_id": posts[0]["batch_id"] if posts else "",
        "auto_publish": auto_publish,
        "sent_at": datetime.now().isoformat(),
        "posts": posts,
    }

    print(f"\nSending {len(posts)} post(s) to Make.com...")
    print(f"  Auto-publish: {auto_publish}")

    try:
        response = requests.post(target_url, json=payload, timeout=10)
        if response.status_code == 200:
            print("  Sent successfully.\n")
        else:
            print(f"  Webhook returned {response.status_code}: {response.text}\n")
    except requests.RequestException as e:
        print(f"  Failed to reach webhook: {e}\n")


def main():
    parser = argparse.ArgumentParser(description="Claude Social Media Content Agent")
    subparsers = parser.add_subparsers(dest="command")

    gen = subparsers.add_parser("generate", help="Generate a new weekly batch")
    gen.add_argument("--topic", type=str, help="Topic or theme for the batch")
    gen.add_argument("--pillar", choices=["proof", "education", "perspective", "behind_the_scenes"])
    gen.add_argument("--send", action="store_true", help="Send to Make.com immediately after generating")

    subparsers.add_parser("preview", help="Preview posts pending approval")
    subparsers.add_parser("send", help="Send pending posts to Make.com webhook")

    args = parser.parse_args()

    if args.command == "generate":
        cmd_generate(args)
    elif args.command == "preview":
        cmd_preview(args)
    elif args.command == "send":
        cmd_send(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
