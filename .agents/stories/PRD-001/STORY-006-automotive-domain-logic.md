---
id: STORY-006
prd: PRD-001
slug: automotive-domain-logic
title: Automotive Domain Logic & Specialized Prompts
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
blocks: [STORY-010]
skills: [building-pydantic-ai-agents]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-006: Automotive Domain Logic & Specialized Prompts

## Description

As a car market analyst, I want the agent to understand automotive terms and specific brands (0km, Chinese brands), so that I get accurate comparisons and recommendations.

## Acceptance Criteria

- [ ] Given a query about "Chinese brands", when the agent searches the database, then it correctly identifies brands like BYD, GWM, Changan, etc.
- [ ] Given a comparison request (e.g., "BYD vs Toyota 0km"), when processed, then the agent generates SQL that retrieves relevant specs and prices for both.
- [ ] Given a recommendation request (e.g., "Best 0km under $30k"), when processed, then the agent applies appropriate filters and sorting in the SQL query.
- [ ] Given automotive jargon (e.g., "SUV", "sedan", "fuel efficiency"), when used in a prompt, then the agent correctly maps them to the database columns.

## Technical Notes

- Enhance the agent's system prompt with domain-specific knowledge about the Argentine car market.
- Provide examples of common queries and their corresponding SQL structures in the prompt.
- Reference `building-pydantic-ai-agents` skill: "Create/configure agents, choose output types, use deps, define specs, or pick run methods."

## Dependencies

- **Blocked by**: STORY-003
- **Blocks**: STORY-010

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 1, 5, 7
