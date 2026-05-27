---
id: STORY-011
prd: PRD-001
slug: sql-error-feedback-ui
title: SQL Error Feedback in UI
type: enhancement
priority: medium
complexity: small
phase: "Phase 4: Polish & Validation"
status: todo
labels: [frontend, ai]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: [STORY-005, STORY-008]
blocks: []
skills: [shadcn]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-011: SQL Error Feedback in UI

## Description

As a user, I want to see if the agent had to correct itself, so that I have transparency about the data retrieval process.

## Acceptance Criteria

- [ ] Given an agent run that involved a self-correction (failed SQL retry), when the response is rendered, then a subtle indicator or "debug log" (collapsible) shows the corrected error.
- [ ] Given a fatal SQL error, when the agent fails to recover, then the technical error message is presented in a way that helps the user rephrase their question.

## Technical Notes

- Use Shadcn/ui `Collapsible` or `Accordion` for displaying internal agent steps/errors.
- Reference `shadcn` skill: "Callouts use Alert. Don't build custom styled divs."

## Dependencies

- **Blocked by**: STORY-005, STORY-008
- **Blocks**: None

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 4, 7, 14
