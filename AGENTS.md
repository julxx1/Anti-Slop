# Mandatory design protocol

Apply to every user-facing design task: new UI, redesign, branding, dashboards, websites, apps, prototypes and visual changes. Preserve user requirements, existing design contracts, security and accessibility. These rules do not override higher-priority instructions. Do not redesign unrelated areas.

## Non-negotiable gates
1. Read `skills/design-director/SKILL.md`, `rules/anti-patterns.md` and `rules/quality-gates.md`. Load the other relevant skills before implementation.
2. Inspect the existing project and actual content. Identify audience, jobs, constraints, device, data density, existing conventions and implementation boundaries. Never invent customer metrics, functionality, research or test results.
3. Define a one-sentence concept and intended emotion; compare at least two materially different directions privately, select one based on task fit. Record rationale in the design brief. For small changes, use an abbreviated brief and preserve the product language.
4. Establish a focal point, content hierarchy, layout, typography, color, interaction and accessibility strategy. Design around actual tasks, not around available components. Prefer familiar controls for high-stakes or routine actions; innovate where it improves the experience.
5. Implement real behavior, responsive layout and all applicable states. Do not hide essential functionality for aesthetic effect. Use existing dependencies when sensible. Never add decorative AI imagery or fake progress by default.
6. Inspect actual rendered results at target sizes and exercise interactions where tooling permits. Run repository checks and project tests. Fix failures and recheck. Never claim a check passed if it was not run.
7. Deliver an audit: evidence, tradeoffs, exceptions, remaining blockers and score using the rubric. Do not label the design complete if a hard gate fails. A score is not proof of originality.

## Enforcement
MUST = requirement; SHOULD = default subject to documented rationale. User-approved exceptions must be scoped and recorded; accessibility, truthfulness and safety remain non-negotiable. No aesthetic recipe is mandatory for every product. A black-and-white editorial interface can be just as generic as a purple gradient. Do not replace one template with another.

Use `templates/design-brief.md` and `templates/design-review.md`. In a target project, keep these as `.design/brief.md` and `.design/review.md` when appropriate. Use `python3 scripts/audit.py PATH` for heuristic review; `--strict` fails on findings, not on subjective scores. Read its limitations. Do not evade the checker by renaming tokens or hiding code.
