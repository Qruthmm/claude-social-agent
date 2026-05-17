import os
import fal_client
from config.platform_specs import FAL_MODEL, IMAGE_NEGATIVE_PROMPT, IMAGE_STYLE_GUIDE

ASPECT_RATIOS = {
    "linkedin": "16:9",
    "facebook": "16:9",
    "instagram": "1:1",
}


def generate_image(image_prompt: str, platform: str) -> str:
    """
    Calls fal.ai flux/schnell with Claude's image prompt.
    Returns the image URL (hosted by fal.ai, valid for ~1 hour).
    """
    full_prompt = f"{IMAGE_STYLE_GUIDE} {image_prompt}"
    aspect_ratio = ASPECT_RATIOS.get(platform, "16:9")

    result = fal_client.subscribe(
        FAL_MODEL,
        arguments={
            "prompt": full_prompt,
            "negative_prompt": IMAGE_NEGATIVE_PROMPT,
            "image_size": aspect_ratio,
            "num_images": 1,
            "num_inference_steps": 4,
        },
    )

    return result["images"][0]["url"]


def generate_images_for_batch(posts: list[dict]) -> list[dict]:
    """
    Generates one image per post, attaches the URL, returns updated posts.
    Skips image generation if FAL_KEY is not set (for offline testing).
    """
    fal_key = os.environ.get("FAL_KEY", "")
    if not fal_key or fal_key in ("...", "your-key-here"):
        print("  [image_generator] FAL_KEY not configured — skipping image generation")
        return posts

    for post in posts:
        platform = post["platform"]
        image_prompt = post["content"].get("image_prompt", "")
        if not image_prompt:
            continue

        print(f"  Generating image for {platform}...")
        try:
            url = generate_image(image_prompt, platform)
            post["image_url"] = url
            print(f"  Image ready: {url[:60]}...")
        except Exception as e:
            print(f"  Image generation failed for {platform}: {e}")
            post["image_url"] = None

    return posts
