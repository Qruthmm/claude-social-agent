PLATFORM_SPECS = {
    "linkedin": {
        "max_chars": 3000,
        "optimal_chars": 1200,
        "hook_max_chars": 180,
        "hashtag_count_min": 3,
        "hashtag_count_max": 5,
        "hashtags_inline": False,
        "tone": "professional but direct — no corporate speak",
        "hook_rule": "consequence-first, specific number if possible, no question marks",
        "line_break_style": "double line breaks between paragraphs",
        "cta_style": "low friction, single action",
        "image_aspect_ratio": "16:9",
        "approved_hashtags": [
            "#marketingagency",
            "#agencylife",
            "#automation",
            "#makecom",
            "#agencyoperations",
            "#digitalagency",
            "#agencyautomation",
            "#workflowautomation",
            "#martech",
            "#aiautomation",
        ],
    },
    "facebook": {
        "max_chars": 63206,
        "optimal_chars": 400,
        "hashtag_count_min": 0,
        "hashtag_count_max": 3,
        "hashtags_inline": False,
        "tone": "warm and direct — slightly more conversational than LinkedIn",
        "hook_rule": "opens with a story or relatable situation",
        "cta_style": "invite to comment or reply with a keyword",
        "image_aspect_ratio": "16:9",
        "approved_hashtags": [
            "#marketingagency",
            "#automation",
            "#makecom",
            "#agencylife",
        ],
    },
    "instagram": {
        "max_chars": 2200,
        "optimal_caption_chars": 125,
        "visible_before_more_chars": 125,
        "hashtag_count_min": 10,
        "hashtag_count_max": 20,
        "hashtags_inline": False,
        "hashtag_placement": "below caption, separated by line breaks",
        "tone": "punchy and visual-first — caption supports the image, not the other way",
        "hook_rule": "first line must stand alone — it's all that shows in the feed",
        "cta_style": "link in bio reference or save-this-post",
        "image_aspect_ratio": "1:1",
        "approved_hashtags": [
            "#marketingagency",
            "#agencylife",
            "#automation",
            "#makecom",
            "#agencyoperations",
            "#digitalagency",
            "#agencyautomation",
            "#workflowautomation",
            "#martech",
            "#aiautomation",
            "#agencyowner",
            "#agencygrowth",
            "#marketingautomation",
            "#businessautomation",
            "#smallagency",
            "#creativeagency",
            "#nocode",
            "#nocodetool",
            "#zapieralternative",
            "#makescenario",
        ],
    },
}

FAL_MODEL = "fal-ai/flux/schnell"

IMAGE_NEGATIVE_PROMPT = (
    "robots, gears, laptops, handshakes, stock photography clichés, purple, neon, "
    "bright blue, corporate, clipart, cartoons, people, faces, text overlay, "
    "watermarks, low quality, blurry"
)

IMAGE_STYLE_GUIDE = (
    "Warm editorial aesthetic. Linen background tones (#F5F0E8). Espresso (#5C3D2E) and "
    "cappuccino (#C9A46E) accent colors. Clean, minimal composition. "
    "Think: high-end espresso bar meets productive workspace. "
    "No people, no faces, no text in the image."
)
