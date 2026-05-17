BRAND = {
    "company": "Autooly",
    "tagline": "Automation for agencies that are done doing things manually.",
    "founder": "Kulthum Nour",
    "positioning": (
        "Autooly is an automation studio for digital and creative marketing agencies. "
        "We build Make.com workflows, AI systems, and custom automations that eliminate "
        "repetitive manual work — so agency teams can focus on the work that actually "
        "moves clients forward. We are not a SaaS tool. We are not a consultant. "
        "We are a studio that builds and deploys real systems."
    ),
    "target_client": "Digital and creative marketing agencies, 2-20 person teams, US and UK",
    "website": "autooly.com",
    "email": "hello@autooly.com",
    "calendly": "https://calendly.com/kulthum-autooly/agency-audit",
}

VOICE_RULES = [
    "Lead with the result. Then the method. Never the other way.",
    "Specific numbers beat adjectives. '12 hours/week' beats 'significant time savings.'",
    "Short sentences. One idea per. Cut every word that isn't earning its place.",
    "No hedging. 'Could potentially help' → 'saves.'",
    "No jargon beyond what the client already uses: Make.com, CRM, pipeline, Slack",
    "Don't explain what automation is — they already know",
    "First person (I / we) — never 'Autooly provides...'",
    "State results as fact. Not promises. Not possibilities.",
    "Consequence-first headlines. Specific. No question marks.",
    "Body pattern: problem as fact (1 sentence) → what we did (1-2 sentences) → result with number.",
]

BANNED_WORDS = [
    "leverage",
    "synergy",
    "streamline",
    "cutting-edge",
    "empower",
    "revolutionize",
    "world-class",
    "solutions",
    "innovative",
    "game-changer",
    "next-level",
    "seamless",
    "robust",
    "scalable",
    "transformative",
    "holistic",
    "best-in-class",
]

CONTENT_PILLARS = {
    "proof": {
        "weight": 0.40,
        "description": "Show that the systems work. Real results, not hypotheticals.",
        "examples": [
            "This automation saves my client X hours/week — here's how it works",
            "Before: [manual process]. After: [automated outcome].",
        ],
    },
    "education": {
        "weight": 0.25,
        "description": "Short, useful automation knowledge. Agency-specific.",
        "examples": [
            "5 things every 10-person agency should automate first",
            "Why your client reports are still manual (and how to fix it)",
        ],
    },
    "perspective": {
        "weight": 0.20,
        "description": "Opinions. Takes. Things agency founders agree with.",
        "examples": [
            "Most agencies don't need more tools. They need fewer tools that talk to each other.",
            "The first automation every agency should build isn't the most exciting one.",
        ],
    },
    "behind_the_scenes": {
        "weight": 0.15,
        "description": "Working in public. Build trust without selling.",
        "examples": [
            "Building a client onboarding system today — here's the scenario map",
            "Had a discovery call with an agency spending 6 hours/week on reports. Fixed that.",
        ],
    },
}

EXAMPLE_POSTS = {
    "linkedin": [
        {
            "pillar": "proof",
            "hook": "Agency saves 14 hrs/week. One Make.com scenario.",
            "body": (
                "They were building client reports by hand. Every week. Four hours, minimum.\n\n"
                "We built one Make.com scenario. Now it runs on Monday morning and nobody touches it.\n\n"
                "The system pulls data from their ad platforms, formats it into their branded template, "
                "and sends it to clients automatically.\n\n"
                "14 hours/week back. $0 extra headcount."
            ),
            "cta": "Book a free audit → autooly.com",
        },
        {
            "pillar": "education",
            "hook": "Leads used to sit 48 hours before follow-up. Not anymore.",
            "body": (
                "Most agencies lose deals in the gap between form submission and first contact.\n\n"
                "We built a 5-step lead follow-up system. Form fills → instant Slack alert → "
                "automated email → CRM entry → reminder at 24 hours if no reply.\n\n"
                "Live in 5 days. $997 flat."
            ),
            "cta": "DM me 'follow-up' if you want to see the scenario.",
        },
    ],
    "facebook": [
        {
            "pillar": "proof",
            "headline": "A marketing agency was spending 6 hours every Friday on reports. Now it takes zero.",
            "body": (
                "They had two people pulling numbers from Google Ads, Meta, and LinkedIn. "
                "Every. Single. Friday.\n\n"
                "We automated the entire thing with Make.com. "
                "Branded PDF report, delivered to clients at 8am. No one touches it.\n\n"
                "That's 312 hours/year back. For two people. On one workflow."
            ),
            "cta": "If your team does this manually, reply 'reports' and I'll tell you what it would take to fix it.",
        }
    ],
    "instagram": [
        {
            "pillar": "proof",
            "caption": "Agency saves 14 hrs/week. One scenario in Make.com.",
            "hashtags": ["#agencyautomation", "#makecom", "#marketingagency", "#digitalagency", "#agencylife"],
        }
    ],
}
