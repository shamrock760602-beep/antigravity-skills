# Impeccable Commands, Modes & Routing Reference

## 1. Surface Modes
Choose the mode from the requested surface, not the product, and persist it only in that surface brief:
- **Persuade:** Visitor decides and acts (landing pages, marketing, campaigns, pricing). Full commitment, bold distinct work, real imagery when needed.
- **Operate:** Visitor completes a task (app UI, dashboards, editors, admin, settings, tools). Scanability, consistency, native expectations outrank expression.
- **Read:** Visitor understands something (docs, articles, guides, help, changelogs). Structure for comprehension and reading comfort.
- **Experience:** Visitor is inside the work itself (portfolios, galleries, showcases). Let the artifact lead from the first viewport.
See [new-work.md](../reference/new-work.md) and [operate.md](../reference/operate.md).

## 2. Commands Table
| Command | Category | Description | Reference |
|---|---|---|---|
| `craft [feature]` | Build | Deprecated alias for ordinary new-work | [reference/craft.md](../reference/craft.md) |
| `shape [feature]` | Build | Plan UX/UI before writing code | [reference/shape.md](../reference/shape.md) |
| `init` | Build | Capture durable product context in PRODUCT.md | [reference/init.md](../reference/init.md) |
| `document` | Build | Generate DESIGN.md from existing project code | [reference/document.md](../reference/document.md) |
| `extract [target]` | Build | Pull reusable tokens and components into design system | [reference/extract.md](../reference/extract.md) |
| `critique [target]` | Evaluate | UX design review with heuristic scoring | [reference/critique.md](../reference/critique.md) |
| `audit [target]` | Evaluate | Technical quality checks (a11y, perf, responsive) | [reference/audit.md](../reference/audit.md) · native: [reference/audit.native.md](../reference/audit.native.md) |
| `polish [target]` | Refine | Final quality pass before shipping | [reference/polish.md](../reference/polish.md) |
| `bolder [target]` | Refine | Amplify safe or bland designs | [reference/bolder.md](../reference/bolder.md) |
| `quieter [target]` | Refine | Tone down aggressive or overstimulating designs | [reference/quieter.md](../reference/quieter.md) |
| `distill [target]` | Refine | Strip to essence, remove complexity | [reference/distill.md](../reference/distill.md) |
| `harden [target]` | Refine | Production-ready: errors, i18n, edge cases | [reference/harden.md](../reference/harden.md) |
| `onboard [target]` | Refine | Design first-run flows, empty states, activation | [reference/onboard.md](../reference/onboard.md) |
| `animate [target]` | Enhance | Add purposeful animations and motion | [reference/animate.md](../reference/animate.md) |
| `colorize [target]` | Enhance | Add strategic color to monochromatic UIs | [reference/colorize.md](../reference/colorize.md) |
| `typeset [target]` | Enhance | Improve typography hierarchy and fonts | [reference/typeset.md](../reference/typeset.md) |
| `layout [target]` | Enhance | Fix spacing, rhythm, and visual hierarchy | [reference/layout.md](../reference/layout.md) |
| `delight [target]` | Enhance | Add personality and memorable touches | [reference/delight.md](../reference/delight.md) |
| `overdrive [target]` | Enhance | Push past conventional limits | [reference/overdrive.md](../reference/overdrive.md) |
| `clarify [target]` | Fix | Improve UX copy, labels, and error messages | [reference/clarify.md](../reference/clarify.md) |
| `adapt [target]` | Fix | Adapt for different devices and screen sizes | [reference/adapt.md](../reference/adapt.md) · native: [reference/adapt.native.md](../reference/adapt.native.md) |
| `optimize [target]` | Fix | Diagnose and fix UI performance | [reference/optimize.md](../reference/optimize.md) |
| `live` | Iterate | Visual variant mode in browser | [reference/live.md](../reference/live.md) |
| `generate [n] [action] [element]` | Iterate | Variants/alternatives in live browser | [reference/generate.md](../reference/generate.md) |

## 3. Routing & Utility Subcommands
- **No argument:** read [routing.md](../reference/routing.md) and present its context-aware menu; wait for user selection before running any command.
- **Explicit/implied command:** load its reference (native variant on native platforms) and follow it. Ask once if two commands fit.
- **Workflow questions:** read [Workflow questions](../reference/routing.md#workflow-questions).
- **General design work:** missing `PRODUCT.md` routes new surface/world through `init`, then `new-work`; narrow refinement proceeds on incumbent code per `impeccable context` and offers `init` afterward. `teach` aliases `init`. After `init` writes `PRODUCT.md`, resume without rerunning `impeccable context`.
- **Pin / Unpin:** `.agent/skills/impeccable/scripts/impeccable pin <pin|unpin> <command>` (report concisely; relay stderr verbatim on error).
- **Hooks:** `/impeccable hooks <on|off|status|ignore-rule|ignore-file|ignore-value|reset>` -> load [reference/hooks.md](../reference/hooks.md).
- **Doctor:** `/impeccable doctor` -> load [reference/doctor.md](../reference/doctor.md).
- **Foundations:** `/impeccable foundations [id]` -> runs `.agent/skills/impeccable/scripts/impeccable foundations` and loads [reference/foundations.md](../reference/foundations.md).
