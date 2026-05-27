---
id: PRD-001
slug: autos-analysis-ai
title: Autos Analysis AI
status: draft
base_branch: main
epic_branch: epic/PRD-001-autos-analysis-ai
created: 2026-05-20
updated: 2026-05-20
---

# PRD-001: Autos Analysis AI

## 1. Executive Summary
Autos Analysis AI is a full-stack application designed to provide intuitive, natural language access to automotive datasets. Users can interact with a chatbot powered by **Pydantic AI** to perform analytical queries on a PostgreSQL database containing vehicle information. The application ensures data security by restricting the AI agent to read-only operations and maintains user context through session persistence stored in a local SQLite database.

The MVP focuses on enabling car market analysts and enthusiasts to ask complex questions like "What is the average price of electric cars by brand?" or "Show me the top 5 most fuel-efficient SUVs from 2022" without needing to write SQL. It has a special focus on the **0km market and emerging brands (e.g., Chinese manufacturers like BYD, GWM, Changan)**, allowing users to compare models and receive data-driven recommendations.

## 2. Mission
To democratize data analysis by bridging the gap between natural language and structured databases, specifically in the automotive sector.
- **Data Integrity**: Ensure accurate translation of user intent to SQL.
- **Security First**: Absolute restriction to `SELECT` queries to prevent data modification.
- **User Continuity**: Session management for UI display, while keeping LLM prompts stateless for efficiency.
- **Intelligent Self-Correction**: Agent attempts to resolve schema or query errors autonomously before reporting.
- **Performance**: Low-latency responses through optimized backend and parallelized frontend operations.

## 3. Target Users
- **Car Dealership Managers**: To analyze market trends and price 0km inventory.
- **Market Analysts**: To gather insights on vehicle specifications and pricing, especially Chinese brands.
- **Prospective Buyers**: To compare 0km models and get recommendations based on performance and price.

## 4. MVP Scope

### In Scope
- [x] **Chatbot Interface**: Real-time interaction with the AI agent.
- [x] **Natural Language to SQL**: Automatic generation and execution of `SELECT` queries.
- [x] **Session Persistence (UI Only)**: Storing and retrieving chat history using SQLite for display, but prompts remain stateless.
- [x] **Database Exploration**: Agent can discover any table within the provided PostgreSQL schema.
- [x] **Comparisons & Recommendations**: Agent logic specifically tailored to compare 0km brands and models.
- [x] **Self-Correction**: Agent uses error feedback to retry failed queries.
- [x] **Strict Security**: Regex-based and LLM-based validation of SQL queries (read-only).

### Out of Scope
- [ ] **Data Modification**: No support for `INSERT`, `UPDATE`, `DELETE`, or `DROP`.
- [ ] **User Authentication**: Simple session-based tracking for the MVP.
- [ ] **Complex Charts**: Initial output will be text and markdown tables.
- [ ] **Image Uploads**: No support for analyzing images of cars.
- [ ] **Long-term Memory in Prompts**: The LLM will not receive full history in every prompt; each interaction is treated as an independent analytical task.

## 5. User Stories
- **As a manager**, I want to ask "What is the average price of SUVs from 2020?" so I can price my stock competitively.
- **As an enthusiast**, I want to compare "BYD vs Toyota 0km models" to understand the value proposition of emerging brands.
- **As a researcher**, I want to ask "Recommend the best 0km car under $30k based on mileage" to evaluate fuel efficiency.
- **As a returning user**, I want to see my previous questions and answers in the sidebar so I don't lose my progress.
- **As a user**, I want the agent to automatically fix its query if it makes a typo in a table name.

## 6. Core Architecture & Patterns
Following the established project standards:

### Backend (FastAPI + Pydantic AI)
- **Modular Structure**: Routers for `sessions` and `chat`.
- **Stateless Agent Logic**: Each chat request starts with a fresh context, though the user can see history in the UI.
- **Dependency Injection**: For database connections and AI agent configuration.
- **Functional Approach**: Favoring plain functions and Pydantic models (RORO pattern).
- **Early Returns**: Handling validation and security errors at the entry points.
- **Async Operations**: All DB and LLM calls are asynchronous to avoid blocking.

### Frontend (React + Shadcn/ui)
- **Declarative Routing**: Using `react-router` with `BrowserRouter`.
- **Atomic Components**: Utilizing **Shadcn/ui** for high-quality, accessible UI elements.
- **Performance**: Implementing **Vercel React Best Practices** (e.g., parallelizing initial data fetches, avoiding waterfalls).
- **State Management**: Local component state for chat, with persistence via backend API for history display.

## 7. Tools/Features

### AI Agent Tools
- `list_tables`: Lists available tables in the PostgreSQL database.
- `get_table_metadata`: Fetches columns, types, and descriptions for a specific table.
- `execute_query`: Executes the validated `SELECT` query and returns the dataset.
- **Self-Correction Loop**: If `execute_query` returns a database error, the agent receives the error message and is prompted to fix the SQL and retry.

### Session Management
- Automatically create/resume sessions.
- Store message history (role, content, timestamp) in SQLite.
- **Stateless Prompts**: The backend fetches history only for initial UI load, but doesn't feed it back to the LLM for every message (unless explicitly requested for context).

## 8. Technology Stack
- **Backend**:
  - Python 3.10+
  - FastAPI (Web framework)
  - Pydantic AI (Agentic framework)
  - SQLModel (ORM for SQLite)
  - SQLAlchemy 2.0 (Query builder for PostgreSQL)
  - asyncpg (PostgreSQL driver)
  - SQLite (Local session storage)
- **Frontend**:
  - React 18+
  - Vite (Build tool)
  - React Router (Routing)
  - Tailwind CSS (Styling)
  - Shadcn/ui (Component library)
  - Lucide React (Icons)
- **Infrastructure**:
  - OpenRouter (LLM Gateway - Model: e.g., `google/gemini-2.0-flash-001`)
  - PostgreSQL (Analytical database)

## 9. Security & Configuration
- **SQL Validation**:
  - Strict whitelist of `SELECT` keyword.
  - Blacklist of DDL/DML keywords (`DROP`, `TRUNCATE`, `DELETE`, etc.).
  - LLM instruction to never perform destructive actions.
- **Environment Variables**:
  - `POSTGRES_URL`: Connection string for analytical DB.
  - `SQLITE_URL`: Local path for session storage.
  - `OPENROUTER_API_KEY`: API key for LLM access.
- **Rate Limiting**: Basic throttling on the backend chat endpoint.

## 10. API Specification
- `GET /api/sessions`: List all active/past sessions.
- `GET /api/sessions/{session_id}`: Get details and message history.
- `POST /api/sessions`: Start a new conversation.
- `POST /api/sessions/{session_id}/chat`: Send user message, get agent response.
- `DELETE /api/sessions/{session_id}`: Clear a session.

## 11. Success Criteria
- [ ] Agent correctly identifies the `cars` table schema.
- [ ] 90% of valid natural language queries result in correct SQL `SELECT` statements.
- [ ] Zero unauthorized data modification attempts succeed.
- [ ] Chat history persists across browser refreshes.
- [ ] Frontend adheres to Shadcn/ui and Vercel performance standards.

## 12. Implementation Phases
### Phase 1: Foundation (Backend)
- Setup FastAPI project structure.
- Configure SQLite (SQLModel) and PostgreSQL (asyncpg) connections.
- Implement basic Pydantic AI agent with `list_tables` tool.

### Phase 2: Intelligence (Agent & Tools)
- Refine `execute_query` tool with strict security validation.
- Prompt engineering for automotive data analysis.
- Unit tests for SQL validation logic.

### Phase 3: Interface (Frontend)
- Setup React project with Tailwind and Shadcn/ui.
- Implement Chat UI and Session Sidebar.
- Integrate with Backend API.

### Phase 4: Polish & Validation
- End-to-end testing of user stories.
- Performance audit and optimization.
- Documentation and final deployment steps.

## 13. Future Considerations
- Support for multiple analytical datasets.
- Interactive charts (recharts) for data visualization.
- User accounts and cloud-based session sync.
- Advanced filtering and export to CSV/Excel.

## 14. Risks & Mitigations
- **Risk**: Hallucinated SQL queries that fail to execute.
  - **Mitigation**: Robust error handling that feeds execution errors back to the agent for self-correction.
- **Risk**: SQL injection via natural language.
  - **Mitigation**: Strict `SELECT`-only regex and LLM system prompt instructions.
- **Risk**: High latency for complex queries.
  - **Mitigation**: Implement row limits and timeouts for all executed queries.

## 15. Appendix
- Skills referenced: `building-pydantic-ai-agents`, `fastapi-python`, `react-router-declarative-mode`, `shadcn`, `vercel-react-best-practices`.
- Base dataset: A sample "Cars" dataset including brand, model, year, price, mileage, fuel type.
