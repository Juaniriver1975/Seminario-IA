---
id: STORY-009
prd: PRD-001
slug: session-sidebar-history
title: Session Sidebar & History Display
type: feature
priority: high
complexity: medium
phase: "Phase 3: Interface (Frontend)"
status: todo
labels: [frontend, ui]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: [STORY-002, STORY-007]
blocks: [STORY-010]
skills: [shadcn, react-router-declarative-mode]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-009: Session Sidebar & History Display

## Description

As a returning user, I want to see my previous sessions in a sidebar, so that I can switch between different analytical tasks.

## Acceptance Criteria

- [ ] Given the Sidebar, when it loads, then it displays a list of all saved sessions fetched from the API.
- [ ] Given a session item in the sidebar, when clicked, then the application navigates to that session's route and loads its history.
- [ ] Given the "New Chat" button, when clicked, then a new session is created and the UI is cleared.
- [ ] Given a session item, when I click the "Delete" icon, then the session is removed from the list and the database.

## Technical Notes

- Use Shadcn/ui `Sidebar` component if available, or compose with `ScrollArea` and `Button`.
- Use `NavLink` for active session styling.
- Reference `react-router-declarative-mode` skill: "NavLink Active States: Use NavLink for navigation with active styling."
- Reference `shadcn` skill: "Compose, don't reinvent. Dashboard = Sidebar + Card + Chart + Table."

## Dependencies

- **Blocked by**: STORY-002, STORY-007
- **Blocks**: STORY-010

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 5, 7, 10
