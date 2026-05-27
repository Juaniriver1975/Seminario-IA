---
id: STORY-003
prd: PRD-001
slug: ai-agent-core-setup
title: AI Agent Core Setup (Pydantic AI)
type: feature
priority: high
complexity: medium
phase: "Phase 1: Foundation (Backend)"
status: todo
labels: [backend, ai]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: [STORY-001]
blocks: [STORY-004, STORY-005]
skills: [building-pydantic-ai-agents, fastapi-python]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-003: AI Agent Core Setup (Pydantic AI)

## Description

As a developer, I want to configure the Pydantic AI agent with basic tools, so that it can start interacting with the database schema.

## Acceptance Criteria

- [ ] Given the Pydantic AI agent, when initialized, then it uses the `google/gemini-2.0-flash-001` model (via OpenRouter).
- [ ] Given the `list_tables` tool, when called by the agent, then it returns the names of all tables in the PostgreSQL analytical database.
- [ ] Given the `get_table_metadata` tool, when called with a table name, then it returns the columns, types, and descriptions for that table.
- [ ] Given a natural language prompt about "what data is available", when processed, then the agent correctly uses the tools to explore the schema.

## Technical Notes

- Use `pydantic_ai.Agent` to define the agent.
- Implement tools using `@agent.tool` or `@agent.tool_plain`.
- Use `RunContext` for passing DB dependencies to tools.
- Reference `building-pydantic-ai-agents` skill: "Model strings need the provider prefix: 'openai:gpt-5.2' not 'gpt-5.2'."
- Reference `building-pydantic-ai-agents` skill: "@agent.tool requires RunContext as first param; @agent.tool_plain must not have it."

## Dependencies

- **Blocked by**: STORY-001
- **Blocks**: STORY-004, STORY-005

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 7, 8
