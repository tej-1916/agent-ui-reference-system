# Agent UI Reference System

A reusable context repository for coding agents that repeatedly generate the same generic website.

This repository does **not** give the agent one more template. It gives it a process:

1. Generate a design brief before writing UI code.
2. Select references by purpose, not by copying one whole website.
3. Define a visual grammar and explicit anti-patterns.
4. Build the page from reusable registries/components.
5. Render, inspect, score, and revise the result.

## Recommended stack

- Next.js or Vite + React
- TypeScript
- Tailwind CSS
- shadcn/ui for accessible primitives
- Magic UI or 21st.dev for selected effects/components
- Playwright for screenshots and visual checks

Do not install every component. Search for and install only components justified by the brief.

## Fast setup

Clone this repository beside your app, or copy its files into your app:

```bash
git clone <your-repository-url> agent-ui-reference-system
cd your-project
cp ../agent-ui-reference-system/AGENTS.md .
cp -r ../agent-ui-reference-system/docs .
cp -r ../agent-ui-reference-system/design-system .
cp -r ../agent-ui-reference-system/prompts .
cp -r ../agent-ui-reference-system/scripts .
```

Generate a fresh brief:

```bash
python3 scripts/generate_brief.py   --product "AI operations platform"   --audience "operations teams"   --goal "book a product demo"   --seed 17
```

Then tell your agent:

> Read AGENTS.md and CURRENT-BRIEF.md. Do not write code until you have produced the required design plan and reference map.

Run the anti-template audit after generation:

```bash
python3 scripts/design_audit.py src
```

## Connecting component sources

### Magic UI MCP

Example MCP configuration is in `.mcp.json.example`.

### 21st.dev agent skill

For clients supporting agent skills:

```bash
npx skills add 21st-dev/skill
```

### shadcn GitHub registry

This repository contains `registry.json`, so you can publish it as a public GitHub repository and install the agent rules into another project:

```bash
pnpm dlx shadcn@latest add YOUR_GITHUB_USERNAME/YOUR_REPO/agent-ui-system
```

Validate it:

```bash
pnpm dlx shadcn@latest registry validate YOUR_GITHUB_USERNAME/YOUR_REPO
```

## Core rule

A reference is evidence, not a template.

Use one source for information architecture, another for typography, another for interaction, and another for visual mood. Never reproduce a complete third-party website.
