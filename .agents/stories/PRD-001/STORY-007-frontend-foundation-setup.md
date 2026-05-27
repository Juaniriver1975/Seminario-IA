---
id: STORY-007
prd: PRD-001
slug: frontend-foundation-setup
title: Frontend Project Structure and Routing
type: technical
priority: high
complexity: small
phase: "Phase 3: Interface (Frontend)"
status: todo
labels: [frontend, routing]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: []
blocks: [STORY-008, STORY-009]
skills: [react-router-declarative-mode, vercel-react-best-practices]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-007: Frontend Project Structure and Routing

## Description

As a developer, I want to set up the React project with Tailwind, Shadcn/ui, and React Router, so that I have a modern and performant base for the UI.

## Acceptance Criteria

- [ ] Given a fresh React project (Vite), when I install the dependencies, then the application starts and renders a basic home page.
- [ ] Given the routing configuration, when I navigate to `/`, `/sessions/:id`, then the correct components are rendered using `react-router`.
- [ ] Given the Tailwind CSS setup, when I use utility classes, then the styles are correctly applied.
- [ ] Given the Shadcn/ui initialization, when I add a component (e.g., Button), then it is correctly styled and usable.

## Technical Notes

- Use `BrowserRouter`, `Routes`, and `Route` from `react-router`.
- Follow the atomic component structure.
- Reference `react-router-declarative-mode` skill: "Basic Route Setup: Configure routes with JSX using <Routes> and <Route>."
- Reference `vercel-react-best-practices` skill: "bundle-barrel-imports - Import directly, avoid barrel files."

## Dependencies

- **Blocked by**: None
- **Blocks**: STORY-008, STORY-009

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 6, 8, 12
