---
id: 1
title: Create Todo App Constitution
stage: constitution
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: Claude Sonnet 4.5
command: sp.constitution
labels: [constitution, spec-driven-development, python, todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

```text
You are a senior software architect.

Create a Markdown Constitution file for "Phase-1: Todo In-Memory Python Console App".

Project Rules:
- This project MUST follow Spec-Driven Development.
- No manual coding is allowed.
- All code must be generated via Claude Code based strictly on specifications.
- Specifications must be refined until the generated output is correct.

Technology Constraints:
- Python version: 3.13+
- Runtime: Console-based CLI
- Data storage: In-memory only (no database, no files)
- Environment: UV-based Python project

Design Principles:
- Simple and readable code
- Clear separation of concerns
- Clean project structure
- Explicit error handling
- Deterministic CLI behavior

Development Workflow:
1. Write feature specifications in Markdown
2. Generate an implementation plan
3. Break the plan into tasks
4. Implement tasks via Claude Code only

Deliverables:
- Constitution.md
- specs-history folder with all specs
- src folder with generated Python code
- README.md and CLAUDE.md

Prohibited Actions:
- Writing code manually
- Skipping specifications
- Adding features not defined in specs

The Constitution should act as a strict contract that governs all future code generation.
```

## Response snapshot

Created the constitution file for the Phase-1 Todo In-Memory Python Console App project, establishing core principles including Spec-Driven Development, No Manual Coding, Specification-Governed Implementation, Technology Constraint Compliance, Simple and Readable Code, and Clean Architecture. The constitution also defines technology constraints, development workflow, prohibited actions, and deliverable requirements, acting as a strict contract for all future code generation.

## Outcome

- ✅ Impact: Created project constitution file with governing principles
- 🧪 Tests: N/A
- 📁 Files: Updated .specify/memory/constitution.md with project-specific constitution
- 🔁 Next prompts: Generate feature specifications based on constitution
- 🧠 Reflection: Constitution establishes clear boundaries and development methodology for the project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification process