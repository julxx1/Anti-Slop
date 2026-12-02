# Anti-Slop Design System

A portable instruction pack for AI coding and design agents. It demands original, task-driven, accessible, functional product design rather than a fixed aesthetic. Instructions are in English for portability; agents should communicate in the user's language.

## Install in a project
Copy `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `skills/`, `rules/`, `templates/`, `scripts/`, `.cursor/rules/anti-slop.mdc` and `.github/copilot-instructions.md` into your project root. Merge, do not overwrite, existing instruction files. Some agents require explicit skill registration: copy relevant skill folders into the agent's configured skill directory if needed, keeping the shared rules available in the project. Consult your client's supported discovery locations. For an agent without file access, paste AGENTS.md plus relevant rules and skills into its context.

Start a task with: “Read AGENTS.md and follow the anti-slop protocol. Create a product-specific design, implement real behavior, inspect the result and report the quality gates.”

## Contents
- `AGENTS.md`: universal operating contract.
- `skills/`: nine focused Agent Skills with YAML frontmatter.
- `rules/`: anti-patterns and release gates.
- `templates/`: brief and review forms.
- `scripts/audit.py`: dependency-free CSS/source heuristic audit.
- `.github/workflows/design-audit.yml`: example CI for the repo; adapt scan scope for your target app.

Run `python3 scripts/audit.py /path/to/app` for warnings, or add `--strict` to fail on findings. The scanner detects only a narrow subset of suspicious source patterns; screenshots, usability, accessibility and interaction tests are still required. It does not certify originality. No instruction pack can force every AI or override its system constraints. Do not claim otherwise.

## Design philosophy
Familiarity is useful; sameness is not. Originality comes from the product's purpose, information architecture, carefully chosen expressive details and functional craft. Minimalism is optional, not an identity.
