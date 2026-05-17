TOOLS = [
    {
        "name": "generate_linkedin_post",
        "description": (
            "Generate a LinkedIn post for a marketing agency audience. "
            "The hook must be consequence-first and specific. "
            "Body is 2-4 short paragraphs, one idea per sentence. "
            "No question marks in the hook. No corporate jargon. "
            "Hashtags go at the end, never inline."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "hook": {
                    "type": "string",
                    "description": (
                        "First line of the post. Consequence-first. Specific number if possible. "
                        "No question marks. Max 180 characters. "
                        "Example: 'Agency saves 14 hrs/week. One Make.com scenario.'"
                    ),
                },
                "body": {
                    "type": "string",
                    "description": (
                        "Post body. 2-4 short paragraphs separated by blank lines. "
                        "One idea per sentence. Lead with problem as fact, then what was built, "
                        "then the result with a specific number. "
                        "Target 800-1200 characters total including hook."
                    ),
                },
                "cta": {
                    "type": "string",
                    "description": (
                        "Call to action. Low friction. Single action. "
                        "Examples: 'Book a free audit → autooly.com', "
                        "'DM me \"audit\" if this is your agency.'"
                    ),
                },
                "hashtags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": (
                        "3-5 hashtags from the approved list. Vary across posts. "
                        "Approved: #marketingagency #agencylife #automation #makecom "
                        "#agencyoperations #digitalagency #agencyautomation #workflowautomation"
                    ),
                    "minItems": 3,
                    "maxItems": 5,
                },
                "image_prompt": {
                    "type": "string",
                    "description": (
                        "Prompt for fal.ai image generation. Describe a warm editorial flat-lay "
                        "or abstract visual that complements the post. Linen background tones. "
                        "No people, no text, no robots, no gears. 16:9 landscape. "
                        "Example: 'Minimal flat-lay: open notebook, single espresso cup, clean desk. "
                        "Warm linen background. Soft natural light. 16:9 landscape.'"
                    ),
                },
                "content_pillar": {
                    "type": "string",
                    "enum": ["proof", "education", "perspective", "behind_the_scenes"],
                    "description": "Which content pillar this post belongs to.",
                },
            },
            "required": ["hook", "body", "cta", "hashtags", "image_prompt", "content_pillar"],
        },
    },
    {
        "name": "generate_facebook_post",
        "description": (
            "Generate a Facebook post for a marketing agency audience. "
            "More conversational than LinkedIn but still direct. "
            "Opens with a story or relatable situation. "
            "CTA invites a reply or comment with a keyword."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "headline": {
                    "type": "string",
                    "description": (
                        "Opening line. Warm and direct. Can open with a story or situation. "
                        "Max 200 characters. "
                        "Example: 'A marketing agency was spending 6 hours every Friday on reports. "
                        "Now it takes zero.'"
                    ),
                },
                "body": {
                    "type": "string",
                    "description": (
                        "Post body. Slightly more conversational than LinkedIn. "
                        "Target 300-500 characters. One idea per sentence. "
                        "End with the result or insight."
                    ),
                },
                "cta": {
                    "type": "string",
                    "description": (
                        "Call to action. Invite a reply with a keyword or a comment. "
                        "Example: \"Reply 'reports' and I'll tell you what it would take to fix it.\""
                    ),
                },
                "image_prompt": {
                    "type": "string",
                    "description": (
                        "Prompt for fal.ai image generation. Warm editorial aesthetic. "
                        "No people, no text. 16:9 landscape format. "
                        "Match the tone of the post content."
                    ),
                },
                "content_pillar": {
                    "type": "string",
                    "enum": ["proof", "education", "perspective", "behind_the_scenes"],
                    "description": "Which content pillar this post belongs to.",
                },
            },
            "required": ["headline", "body", "cta", "image_prompt", "content_pillar"],
        },
    },
    {
        "name": "generate_instagram_post",
        "description": (
            "Generate an Instagram post for a marketing agency audience. "
            "Caption is punchy and visual-first. "
            "First 125 characters must stand alone — that's all that shows in the feed. "
            "Hashtags go below the caption separated by line breaks."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "caption": {
                    "type": "string",
                    "description": (
                        "The visible caption before 'more'. Max 125 characters. "
                        "Must be punchy and complete on its own. "
                        "Example: 'Agency saves 14 hrs/week. One Make.com scenario. Here's how.'"
                    ),
                },
                "full_caption": {
                    "type": "string",
                    "description": (
                        "The full caption text (without hashtags). "
                        "Expands on the opener. Can be 200-500 characters. "
                        "Direct and specific. Ends with a CTA like 'Link in bio for a free audit.'"
                    ),
                },
                "hashtags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": (
                        "10-20 hashtags. Mix of niche and broad. "
                        "Approved pool: #marketingagency #agencylife #automation #makecom "
                        "#agencyoperations #digitalagency #agencyautomation #workflowautomation "
                        "#martech #aiautomation #agencyowner #agencygrowth #marketingautomation "
                        "#businessautomation #smallagency #creativeagency #nocode #nocodetool"
                    ),
                    "minItems": 10,
                    "maxItems": 20,
                },
                "image_prompt": {
                    "type": "string",
                    "description": (
                        "Prompt for fal.ai image generation. Square 1:1 format. "
                        "Bold, clean visual that reads well as a thumbnail. "
                        "Warm linen tones. No people, no text, no clutter. "
                        "Example: 'Clean square flat-lay: open planner, espresso, minimal workspace. "
                        "Warm linen tones. Top-down angle. 1:1 square format.'"
                    ),
                },
                "content_pillar": {
                    "type": "string",
                    "enum": ["proof", "education", "perspective", "behind_the_scenes"],
                    "description": "Which content pillar this post belongs to.",
                },
            },
            "required": ["caption", "full_caption", "hashtags", "image_prompt", "content_pillar"],
        },
    },
]
