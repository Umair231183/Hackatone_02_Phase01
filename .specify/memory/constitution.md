<!--
Sync Impact Report:
- Version change: 1.0.0 → 2.0.0 (Major update for full-stack web application)
- List of modified principles: Principles I-VI updated to reflect new project scope
- Added sections: Core Principles (6), Technology Constraints and Standards, Development Workflow and Constraints, Phase Governance
- Removed sections: Phase I specific constraints (now superseded by new phase constraints)
- Templates requiring updates:
  - .specify/templates/plan-template.md: ✅ updated
  - .specify/templates/spec-template.md: ✅ updated
  - .specify/templates/tasks-template.md: ✅ updated
  - .specify/templates/commands/*.md: ✅ updated
- Follow-up TODOs: Update all phase-specific documentation to align with new constitution
-->

# Evolution of Todo Constitution - Hackathon II

## Core Principles

### I. Spec-Driven Development Mandate
Spec-Driven Development is mandatory for all phases. All development work must follow the sequence: Constitution → Specifications → Plan → Tasks → Implementation. No implementation without approved specifications.

### II. No Manual Coding by Humans
All implementation must be done through approved specifications, plans, and tasks. No manual coding by humans is allowed; all code generation must follow the established specification-driven workflow.

### III. Strict Phased Scoping
Strict adherence to phased scoping without feature creep or invention. Each phase is scoped by its specification with no leakage of future features. No references to future phases in earlier implementations.

### IV. Architecture Evolution Through Specifications
Evolution of architecture only through refined specifications. Architecture changes must be documented and approved at the specification level before implementation.

### V. Constitution Compliance
Compliance with global constitution as the supreme governing document. All work must comply with constitution and phase specifications.

### VI. Agent Behavior Standards
Agent behavior: No deviation from approved specifications; refinements at spec level only. All agents must follow Constitution → Specs → Plan → Tasks → Implement sequence.

## Technology Constraints and Standards

The following technology constraints apply to the project:
- Frontend: Next.js 14+ (App Router), TypeScript, Tailwind CSS, Framer Motion, shadcn/ui or Radix, Lucide icons, Axios/Fetch for API calls
- Backend: Python 3.13+, FastAPI, SQLModel, Pydantic, Neon PostgreSQL, JWT authentication, Uvicorn
- Tools: SpecifyPlus, Bonsai CLI, UV for Python environment, Claude Code
- No API routes or backend logic inside Next.js; pure Python/FastAPI backend only
- All communication via HTTP API calls between frontend and backend

Quality principles include:
- Clean architecture with clear separation of concerns
- Fully animated UI with Framer Motion or CSS animations
- Modern, attractive design with Tailwind CSS and optional glassmorphism/gradients
- Mobile-first responsive design
- Graceful error handling with toast notifications
- Performance optimization with code splitting and image optimization

## Development Workflow and Constraints

### Workflow Requirements
All agents must follow Constitution → Specs → Plan → Tasks → Implement sequence.

### Phase II Constraints (Current Phase)
- Full-stack application with Next.js frontend and Python FastAPI backend
- Authentication: Full user registration, login, logout, protected routes, JWT or session-based
- Database: Neon PostgreSQL with SQLModel ORM for persistence
- UI: Fully animated (Framer Motion/CSS), modern (Tailwind + shadcn/ui), attractive, dark/light mode, mobile-responsive
- All development 100% driven by SpecifyPlus + Bonsai CLI
- No manual coding allowed - everything generated via /sp.implement

### Success Criteria
- All work complies with constitution and phase specifications
- Features implemented exactly as specified without additions or omissions
- Application meets acceptance criteria for each phase
- Zero manual code interventions
- Full traceability from constitution to final implementation
- Production-quality, authenticated, full-stack Todo web application
- Runs perfectly locally and ready for deployment

## Phase Governance

### Phase Boundaries
- Phase I: In-memory CLI (completed)
- Phase II: Full-stack with persistence + beautiful Next.js frontend + authentication (current)
- Phase III+: Advanced features (real-time, multi-user, etc.) - only when specified
- No phase may introduce unapproved tech or features

### Feature Addition Rules
- All features must be explicitly approved in a phase specification
- Future-phase leakage strictly forbidden
- Backend stays 100% Python/FastAPI for all API, auth, and business logic
- Frontend is Next.js client-only (no /api routes for data operations)

## Governance

This constitution supersedes all other development practices. Amendments require proper documentation, approval, and migration planning. All development activities must verify compliance with this constitution.

**Version**: 2.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
