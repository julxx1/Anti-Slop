# Anti-patterns: reject by default

| Area | Avoid | Replace with |
|---|---|---|
| Layout | centered hero + two CTAs + three equal feature cards; generic sidebar + four KPI cards; bento grid as decoration | task-derived composition; editorial or functional grid; hierarchy based on actual priority |
| Geometry | universal pill buttons, 24px+ rounding on every surface, cards inside cards | intentional shape system; flat grouping; semantic containers |
| Color | neon purple/cyan gradients, gradient headings, arbitrary pastel badges, floating glow blobs | product-specific palette, semantic states, accessible contrast |
| Materials | blanket glassmorphism, blurry shadows, fake chrome, inflatable 3D | coherent depth, restrained surfaces, honest material cues |
| Type | default font with no decision, giant marketing headlines, uppercase microtext, all-bold hierarchy | purposeful type roles, optical spacing, readable sizes, real content |
| Imagery | corporate Memphis, generic robots, stock AI brains, rockets, lightbulbs, sparkles, meaningless node networks | documentary photography, domain-specific diagrams, abstract visual language with purpose |
| Motion | perpetual bouncing, particle fields, fake audio waveforms, gratuitous parallax, every element sliding in | state-driven motion, interruptible transitions, reduced-motion alternatives |
| Copy | “unlock your potential”, “revolutionize”, “seamless”, fabricated reviews and statistics | concrete task language, actual content and explicit sample labels |
| UX | hidden primary actions, hover-only controls, novelty navigation, decorative dashboards | clear affordances, appropriate density, established interaction conventions |
| Function | dead buttons, fake success, hardcoded data posing as live, missing errors | real state, honest placeholders, error recovery and tests |
| Process | first AI output accepted, blind reference copying, screenshot-only verification | explore alternatives, compare against brief, inspect and iterate |

Never treat this table as an automatic blacklist of individual CSS properties. Context matters: e.g., a circular avatar, a semantic gradient in a data visualization, a conventional sidebar or a system font can be correct. Document exceptions for conspicuous combinations that otherwise resemble templates. Do not use decorative badges, gratuitous images, fake depth, or irrelevant features to fill space. Do not sacrifice legibility, accessibility, standard controls or performance for novelty.
