import os
import json
from datetime import datetime
import anthropic
from agent.tools import TOOLS
from agent.prompts import SYSTEM_PROMPT, get_user_message

MODEL = "claude-sonnet-4-6"


class SocialContentAgent:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    def generate_weekly_batch(self, topic_brief: str, pillar: str) -> list[dict]:
        """
        One Claude API call with tool use → 3 platform posts.
        System prompt is cached to cut costs on repeat runs.
        """
        week_label = datetime.now().strftime("%Y-%m-%d (Week %W)")

        response = self.client.messages.create(
            model=MODEL,
            max_tokens=4096,
            system=[
                {
                    "type": "text",
                    "text": SYSTEM_PROMPT,
                    "cache_control": {"type": "ephemeral"},
                }
            ],
            tools=TOOLS,
            tool_choice={"type": "any"},
            messages=[
                {
                    "role": "user",
                    "content": get_user_message(topic_brief, pillar, week_label),
                }
            ],
        )

        self._log_usage(response)
        return self._parse_tool_calls(response, topic_brief, pillar)

    def _parse_tool_calls(self, response, topic_brief: str, pillar: str) -> list[dict]:
        posts = []
        batch_id = datetime.now().strftime("%Y-%m-%d-W%W")

        for block in response.content:
            if block.type == "tool_use":
                platform = block.name.replace("generate_", "").replace("_post", "")
                posts.append(
                    {
                        "id": f"{batch_id}-{platform}",
                        "batch_id": batch_id,
                        "platform": platform,
                        "content": block.input,
                        "topic": topic_brief,
                        "pillar": pillar,
                        "status": "pending_approval",
                        "generated_at": datetime.now().isoformat(),
                        "image_url": None,
                        "approve_url": None,
                        "reject_url": None,
                        "published_at": None,
                        "published_url": None,
                    }
                )

        return posts

    def _log_usage(self, response) -> None:
        usage = response.usage
        cache_read = getattr(usage, "cache_read_input_tokens", 0)
        cache_created = getattr(usage, "cache_creation_input_tokens", 0)
        print(f"  Tokens — input: {usage.input_tokens}, output: {usage.output_tokens}")
        if cache_read or cache_created:
            print(f"  Cache  — read: {cache_read}, created: {cache_created}")
