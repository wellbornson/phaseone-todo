<!-- 
Sync Impact Report:
- Version change: (new) -> 1.0.0
- List of modified principles: Established I. AI-Driven Implementation, II. Spec-Driven Development, III. Clean Code, IV. Phase 1 Constraints.
- Added sections: Technology Stack & Environment, Repository Structure.
- Templates requiring updates: N/A (Initial Setup).
- Follow-up TODOs: Ensure README.md and GEMINI.md reflect these principles.
-->

# The Evolution of Todo Constitution

## Core Principles

### I. AI-Driven Implementation (Non-Negotiable)
No manual coding is allowed. All implementation must be generated via the Gemini CLI. The user acts as the Product Architect; the AI acts as the Lead Developer. Code changes are result of prompt iterations.

### II. Spec-Driven Development (SDD)
Adhere strictly to the SDD workflow: Write Spec → Generate Plan → Break into Tasks → Implement via Gemini CLI. No code is written without a defining specification and plan using Spec-Kit Plus templates.

### III. Clean Code & Modern Standards
Code must adhere to PEP 8 standards. Emphasize modular structure and robust error handling. Documentation and type hinting are required for all public interfaces.

### IV. Phase 1 Constraints
Implementation is limited to a Console-based CLI application. Storage must be In-Memory (list/dict) only; no persistence. Features are restricted to Basic Level: Add, Delete, Update, View, Complete.

## Technology Stack & Environment

- **Manager**: `uv` (for project and dependency management)
- **Language**: Python 3.13+
- **Tooling**: Gemini CLI (for code generation), Spec-Kit Plus (for specifications)
- **OS**: win32 (Windows)

## Repository Structure

- `.specify/memory/constitution.md`: This governance document.
- `specs/`: Directory for all specification files (history).
- `src/`: Source directory for Python code.
- `README.md`: Setup instructions (e.g., `uv venv`, `uv pip install`) and usage.
- `GEMINI.md`: Gemini CLI instructions and prompts used.

## Governance

This constitution supersedes all other project documents. Amendments require a documented plan and user approval. Code reviews must verify that prompts and process (via Gemini CLI) were followed, not just the output.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28