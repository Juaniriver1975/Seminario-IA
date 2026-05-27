---
id: STORY-005
prd: PRD-001
slug: agent-self-correction-loop
title: AI Agent Self-Correction Loop
type: feature
priority: high
complexity: medium
phase: "Phase 2: Intelligence (Agent & Tools)"
status: todo
labels: [backend, ai]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: [STORY-003]
blocks: [STORY-010, STORY-011]
skills: [building-pydantic-ai-agents]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-005: AI Agent Self-Correction Loop

## Description

As a user, I want the agent to fix its own SQL errors, so that I don't see technical failures for simple typos or schema misunderstandings.

## Acceptance Criteria

- [ ] Given a SQL query that fails execution (e.g., "column does not exist"), when the error is returned to the agent, then the agent analyzes the error and generates a corrected query.
- [ ] Given multiple failures, when a maximum retry limit (e.g., 3) is reached, then the agent stops and reports a user-friendly error message.
- [ ] Given a successful recovery, when the query executes correctly after an error, then the user receives the final correct data.

## Technical Notes

- Leverage Pydantic AI's built-in tool retry mechanisms or manual tool-call loop.
- The tool result for a failed query should include the database error message.
- Reference `building-pydantic-ai-agents` skill: "Add Lifecycle Hooks: Use Hooks to intercept model requests, tool calls, and runs."

## Dependencies

- **Blocked by**: STORY-003
- **Blocks**: STORY-010, STORY-011

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 4, 7, 14
