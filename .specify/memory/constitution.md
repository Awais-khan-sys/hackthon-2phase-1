<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Added sections: All principles and sections specific to Todo In-Memory Python Console App
Removed sections: Template placeholders
Templates requiring updates: N/A (this is the first version)
Follow-up TODOs: None
-->
# Phase-1: Todo In-Memory Python Console App Constitution

## Core Principles

### Spec-Driven Development
All development must follow Spec-Driven Development methodology; No code implementation without prior specification; Specifications must be refined until generated output is correct; Strict adherence to specifications prevents feature creep.

### No Manual Coding
No manual code writing is permitted; All code must be generated via Claude Code; Generation must be based strictly on specifications; Any code modifications must follow the same generation process.

### Specification-Governed Implementation
Specifications act as the single source of truth; All code generation must strictly follow specifications; Specifications must be complete before implementation begins; Changes to functionality require specification updates first.

### Technology Constraint Compliance
Python version must be 3.13+; Runtime must be console-based CLI only; Data storage limited to in-memory only (no database, no files); Environment must use UV-based Python project structure.

### Simple and Readable Code
Code must prioritize simplicity and readability; Clear separation of concerns required; Clean project structure mandatory; Explicit error handling must be implemented; Deterministic CLI behavior essential.

### Clean Architecture
Maintain clear separation between business logic and infrastructure; Console interface as the primary interaction point; In-memory data management without persistence; Clear command and query separation; Dependency injection where appropriate.

## Technology Constraints
- Python version: 3.13+
- Runtime: Console-based CLI
- Data storage: In-memory only (no database, no files)
- Environment: UV-based Python project
- No external data persistence mechanisms
- Console input/output as the only interface
- Synchronous operation model

## Development Workflow
1. Write feature specifications in Markdown
2. Generate an implementation plan
3. Break the plan into tasks
4. Implement tasks via Claude Code only
5. Validate generated code against specifications
6. Refine specifications as needed based on implementation feedback

## Prohibited Actions
- Writing code manually
- Skipping specifications
- Adding features not defined in specs
- Using external data storage mechanisms
- Bypassing Claude Code generation
- Implementing GUI or web interfaces
- Adding network connectivity features

## Deliverables Requirements
- Constitution.md: Project governance document
- specs-history folder: All specifications
- src folder: Generated Python code
- README.md: Project documentation
- CLAUDE.md: Claude Code instructions

## Governance

This Constitution acts as a strict contract that governs all future code generation. All development activities must comply with these principles. Amendments require formal documentation and approval process. All team members must acknowledge and follow these principles. Code reviews must verify compliance with constitutional principles. Any deviation from these principles requires explicit approval and documentation.

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29