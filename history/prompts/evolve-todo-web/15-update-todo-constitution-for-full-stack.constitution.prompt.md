---
id: 15
title: Update Todo Constitution for Full-Stack
stage: constitution
date: 2025-12-27
surface: agent
model: GPT-4
feature: evolve-todo-web
branch: 002-evolve-todo-web
user: DELL
command: /sp.constitution
labels: [constitution,full-stack,nextjs,fastapi,authentication,todo,evolution]
links:
  spec: ../specs/002-evolve-todo-web/spec.md
  plan: ../specs/002-evolve-todo-web/plan.md
  tasks: ../specs/002-evolve-todo-web/tasks.md
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - history/prompts/evolve-todo-web/15-update-todo-constitution-for-full-stack.constitution.prompt.md
tests:
 - none
---

## Prompt

```
/sp.constitution Create a single global constitution for the entire "Evolution of Todo – Hackathon II" project (my personal authenticated full-stack Todo web app)

This constitution is the supreme governing document and must remain stable across all phases. All agents, tools (SpecifyPlus, Bonsai CLI, Claude), and humans must obey it without exception.

Project Goal: Build a complete, production-ready, authenticated, full-stack Todo web application  
- Frontend: Next.js (App Router) – modern, animated, attractive, responsive, pixel-perfect UI  
- Backend: Pure Python 3.13+ with FastAPI – NO API routes or backend logic inside Next.js  
- Authentication: Full user registration, login, logout, protected routes, JWT or session-based  
- Database: Neon PostgreSQL with SQLModel ORM  
- Development: 100% driven by SpecifyPlus + Bonsai CLI (Constitution → Specs → Plan → Tasks → Implement)  
- Zero manual coding allowed

Core Principles (non-negotiable):
1. Spec-Driven Development is Mandatory
   - No code may be written without approved specs and tasks
   - Strict order: Constitution → Specs → Plan → Tasks → Implement only
   - Refinements happen only at spec level, never in code
2. No Feature Invention or Deviation
   - Every feature must be explicitly approved in a phase specification
   - Future-phase leakage strictly forbidden
3. Architecture Evolution Only Through Specs
   - Backend stays 100% Python/FastAPI for all API, auth, and business logic
   - Frontend is Next.js client-only (no /api routes, no server actions for data)
   - All communication via HTTP API calls to the separate Python backend
4. Quality & Polish Requirements (no compromises)
   - UI must be fully animated (Framer Motion / CSS), modern (Tailwind + shadcn/ui or similar), attractive (gradients, glassmorphism, illustrations where suitable), dark/light mode, mobile-first responsive
   - Authentication complete: Register, Login, Logout, Protected pages, Password reset (email later), "Remember me"
   - Error handling graceful with toast notifications and animated feedback
   - Loading states, skeletons, smooth transitions everywhere
   - Performance: Fast perceived load, code splitting, image optimization

Technology Stack (fixed for entire project):
- Frontend: Next.js 14+ (App Router), TypeScript, Tailwind CSS, Framer Motion, shadcn/ui or Radix + Lucide icons, Axios/Fetch for API calls
- Backend: Python 3.13+, FastAPI, SQLModel, Pydantic, Neon PostgreSQL, JWT auth (or OAuth2PasswordBearer), Uvicorn
- Tools: SpecifyPlus, Bonsai CLI, UV for Python env, Claude Code
- Deployment-ready mindset (Vercel + Render/Neon later phases)

Phase Governance:
- Phase I: In-memory CLI (already completed)
- Phase II: Full-stack with persistence + beautiful Next.js frontend (no auth yet if separate)
- Phase III+: Authentication, real-time, multi-user, Docker, etc. – introduced only when specified
- No phase may introduce unapproved tech or features

Agent & Human Behavior Rules:
- No manual coding ever
- No copying code from anywhere – everything generated via /sp.implement
- Bonsai CLI and SpecifyPlus are the only allowed code generators
- All prompts must reference this constitution

Success Criteria for Entire Project:
- Fully authenticated, production-quality Todo web app
- Zero missing modern web features (auth, responsive, animations, polish)
- 100% spec-driven & traceable from constitution to final deployable code
- Runs perfectly locally and ready for one-click deploy

This constitution is final and binding for the whole Hackathon II project.
```

## Response snapshot

Successfully updated the project constitution to version 2.0.0 for the "Evolution of Todo - Hackathon II" project. The new constitution reflects the requirements for a full-stack web application with Next.js frontend and Python FastAPI backend.

Key changes made:
- Updated version from 1.0.0 to 2.0.0 (major update for full-stack web application)
- Modified all core principles to reflect the new project scope
- Added comprehensive technology constraints for both frontend and backend
- Included quality principles for modern UI/UX requirements (animations, responsive design, etc.)
- Updated phase governance to reflect Phase I (completed), Phase II (current), and future phases
- Added specific constraints for Phase II (full-stack with authentication, Neon PostgreSQL, etc.)
- Maintained all constitutional compliance requirements

The updated constitution maintains the core values of spec-driven development while expanding the scope to include the requirements for a modern, authenticated, full-stack web application.

## Outcome

- ✅ Impact: Updated constitution to support full-stack web application development
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md
- 🔁 Next prompts: Continue with specification development using /sp.specify
- 🧠 Reflection: Constitution now properly governs the evolution from CLI to full-stack web app

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A