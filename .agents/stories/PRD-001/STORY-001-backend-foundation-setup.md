---
id: STORY-001
prd: PRD-001
slug: backend-foundation-setup
title: Backend project structure and DB connections
type: technical
priority: high
complexity: small
phase: "Phase 1: Foundation (Backend)"
status: todo
labels: [backend, infrastructure]
epic_branch: epic/PRD-001-autos-analysis-ai
plan: null
report: null
commit: null
depends_on: []
blocks: [STORY-002, STORY-003]
skills: [fastapi-python]
created: 2026-05-20
updated: 2026-05-20
---

# STORY-001: Backend project structure and DB connections

## Description

As a developer, I want to set up the FastAPI project structure and establish connections to PostgreSQL and SQLite, so that I have a solid foundation for building the API and agent logic.

## Acceptance Criteria

- [ ] Given a fresh environment, when I run the setup script, then the FastAPI application starts without errors.
- [ ] Given a valid `POSTGRES_URL`, when the application starts, then a connection to the analytical PostgreSQL database is established (using asyncpg).
- [ ] Given a valid `SQLITE_URL`, when the application starts, then the SQLite database is initialized for session storage (using SQLModel/SQLAlchemy).
- [ ] Given the project structure, it follows the modular approach (routers, core, models, services) as defined in the project conventions.

## Technical Notes

- Follow the RORO pattern for functions.
- Use `async def` for DB operations.
- Implement lifespan context manager for DB connections.
- Reference `fastapi-python` skill: "Favor functional, declarative programming over class-based approaches."
- Reference `fastapi-python` skill: "Structure: exported router, sub-routes, utilities, static content, types (models, schemas)."

## Dependencies

- **Blocked by**: None
- **Blocks**: STORY-002, STORY-003

## PRD Reference

Source: [`PRD-001/PRD.md`](../../PRDs/PRD-001-autos-analysis-ai/PRD.md) — section 6, 8, 12
