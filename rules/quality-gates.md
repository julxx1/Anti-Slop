# Release gates and evaluation

## Hard gates (pass / fail / not verified / not applicable with reason)
- User task and primary action clear; actual content used or samples labeled.
- Distinct design rationale tied to product; no unexplained template patterns.
- Real interactions tested: keyboard, mouse/touch where applicable, navigation, validation, loading, errors, empty, success, disabled and permissions.
- Accessibility: semantic elements, accessible names, visible focus, keyboard operation, no color-only meaning; target WCAG 2.2 AA where applicable (normal text 4.5:1, large text 3:1, applicable UI contrast 3:1); respect reduced motion; test with available tools and manual inspection. Do not claim conformance from automated tests alone.
- Responsive: inspect representative viewport sizes (e.g. 360, 768, 1440 CSS px for web) and actual target devices; no unintended overflow, clipping, overlapping controls or lost content; zoom/reflow as applicable.
- Performance: avoid unnecessary dependencies, layout shifts and blocking motion; measure when tooling available. No fabricated timings.
- Security/privacy: no secrets in client code, no misleading permission prompts, no unauthorized data access or actions.
- Verification: report commands and outcomes honestly, distinguish visual inspection from source review.

## Scoring (0–100, subjective review)
Score each dimension 0–5; multiply by weight / 5. 0 absent, 1 poor, 2 weak, 3 competent, 4 distinctive, 5 exceptional with evidence.

| Dimension | Weight |
|---|---:|
| Product-specific identity | 20 |
| Information architecture and usability | 20 |
| Composition and typography | 15 |
| Interaction and state craft | 15 |
| Accessibility and responsive behavior | 15 |
| Engineering and performance | 10 |
| Content precision | 5 |

Target >= 85 and every applicable hard gate passed. A failed or unverified hard gate blocks an unconditional completion claim. A score cannot compensate for accessibility or functionality failures. If tools are unavailable, deliver the work as unverified and list exact tests needed. Review after changes; prioritize critical and high-severity fixes. This rubric is a project policy, not a scientific measure.
