# Alex Karp-Inspired Agentex Agent

This is a simple sync Agentex project that responds in a sharp, strategic voice inspired by Alex Karp's public speaking style.

It is intentionally framed as an AI persona, not the real person.

## What this project does

- Runs as a sync Agentex ACP server
- Uses the OpenAI API for response generation
- Adopts an "Alex Karp-inspired" tone focused on strategy, national security, software leverage, and institutional decision-making

## Local setup

1. Create the environment file:

   ```bash
   cp .env.example .env
   ```

2. Add your OpenAI API key to `.env`.

3. Install dependencies:

   ```bash
   uv sync
   ```

4. Run the agent locally:

   ```bash
   uv run agentex agents run --manifest manifest.yaml
   ```

## Behavior notes

- The agent does not claim to literally be Alex Karp.
- It answers as an AI advisor using a similar communication style: contrarian, strategic, blunt, and focused on mission impact.
- If you want, we can later add memory, retrieval, a web research tool, or a stricter persona guardrail layer.
