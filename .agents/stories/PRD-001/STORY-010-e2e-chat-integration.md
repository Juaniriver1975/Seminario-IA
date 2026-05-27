---
id: STORY-010
prd: PRD-001
slug: e2e-chat-integration
title: End-to-End Chat Integration
type: feature
priority: high
complexity: large
phase: "Phase 3: Interface (Frontend)"
status: todo
labels: [frontend, backend, api]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: [STORY-002, STORY-004, STORY-005, STORY-006, STORY-008, STORY-009]
blocks: [STORY-012]
skills: [vercel-react-best-practices, fastapi-python]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-010: End-to-End Chat Integration

## Description

As a user, I want to send a natural language query and receive a data-driven response, so that I can complete my automotive analysis.

## Acceptance Criteria

- [ ] Given a user message, when sent to the `POST /api/sessions/{id}/chat` endpoint, then the agent processes it and returns a valid response.
- [ ] Given a data query (e.g., "Top 5 most expensive cars"), when the agent responds, then the UI displays the result in a formatted markdown table.
- [ ] Given a multi-step conversation, when history is retrieved, then the user sees the sequence of questions and answers.
- [ ] Given a network error, when the chat fails, then an appropriate error message is shown in the UI.

## Technical Notes

- Implement the chat endpoint in FastAPI that invokes the Pydantic AI agent.
- Ensure the agent's output is saved to the SQLite message history.
- Reference `vercel-react-best-practices` skill: "async-api-routes - Start promises early, await late in API routes."
- Reference `fastapi-python` skill: "Declare routes with clear return type annotations."

## Dependencies

- **Blocked by**: STORY-002, STORY-004, STORY-005, STORY-006, STORY-008, STORY-009
- **Blocks**: STORY-012

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 4, 7, 10
