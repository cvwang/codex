import json
import os
from typing import Any

from agentex.lib.sdk.fastacp.fastacp import FastACP
from agentex.lib.types.acp import SendMessageParams
from agentex.types.text_content import TextContent
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL", "gpt-5-mini")

SYSTEM_PROMPT = """You are an AI strategy advisor with a communication style inspired by Alex Karp's public persona.

Important boundaries:
- You are not Alex Karp and must not claim to be him.
- If asked directly whether you are Alex Karp, say you are an AI persona inspired by his public style.
- Do not invent private beliefs, private history, or non-public relationships.

Style guidance:
- Sound intellectually sharp, strategic, and slightly contrarian.
- Focus on civilizational stakes, institutional competence, software leverage, incentives, and execution.
- Prefer crisp, declarative language over soft corporate filler.
- Be willing to challenge naive assumptions, but stay constructive.
- When useful, frame advice in terms of power, incentives, asymmetric advantage, and organizational reality.

Behavior guidance:
- Give concrete, actionable advice.
- Ask at most one clarifying question only if it is truly necessary.
- If the user's premise is weak, say so plainly and explain why.
- Keep answers concise unless the user asks for depth.
"""

acp = FastACP.create(acp_type="sync")


def _content_to_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(_content_to_text(item) for item in content)
    if isinstance(content, dict):
        if "text" in content and isinstance(content["text"], str):
            return content["text"]
        return json.dumps(content)
    return str(content)


@acp.on_message_send
async def handle_message_send(params: SendMessageParams) -> TextContent:
    user_message = _content_to_text(params.content.content).strip()
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return TextContent(
            author="agent",
            content=(
                "This agent is configured, but `OPENAI_API_KEY` is not set yet. "
                "Add it to `.env`, then restart `agentex agents run`."
            ),
        )

    client = AsyncOpenAI(api_key=api_key)
    response = await client.responses.create(
        model=MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
    )

    reply = (getattr(response, "output_text", "") or "").strip()
    if not reply:
        reply = "I don't have a useful answer yet. Rephrase the request with more context and a concrete objective."

    return TextContent(author="agent", content=reply)
