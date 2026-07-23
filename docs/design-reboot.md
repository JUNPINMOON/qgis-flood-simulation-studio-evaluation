# Design reboot: from a card deck to an evidence-led data story

## Decision

The previous PDF pattern was retired for this public artifact. It relied on small dashboard-like cards and reportlab text boxes, which made the hierarchy weak and allowed layout overflow. The replacement is browser-first, print-safe editorial composition:

1. one assertion per page;
2. one large, local-run visual per page;
3. one narrow interpretation boundary near the relevant result;
4. a fixed 4:5 canvas, an explicit safe area, and no animated or interactive dependency in the PDF;
5. embedded system fonts verified after export.

This is not a cosmetic revision. It changes the unit of communication from "a collection of facts" to "a reviewer can follow the evidence trail."

## What was learned and adopted

| System | Official pattern | Decision for this artifact |
| --- | --- | --- |
| [Tailwind CSS](https://tailwindcss.com/docs/theme) | Theme variables make colors, type, spacing, radii, and shadows a deliberate token layer. | Adopted conceptually as the CSS token layer in `web/carousel.css`; no package is required for static PDF export. |
| [shadcn/ui](https://ui.shadcn.com/docs/theming) | Semantic CSS variables make components ownable and themes replaceable. | Adopted structurally: semantic tokens and small composable visual primitives, without importing an app UI kit into a static document. |
| [Magic UI](https://magicui.design/docs/components/animated-beam) | Motion and visual components can explain integration and flow in interactive products. | Used as a reference for visual energy only. Animation is intentionally excluded because a PDF freezes it and would turn it into decoration. |
| [Flowbite](https://flowbite.com/docs/getting-started/introduction/) | Ready-made Tailwind components and page blocks can accelerate interactive product UI. | Evaluated but not added. Its broad app/marketing block language would dilute a bespoke, evidence-led technical story and add a second component convention. |

The current Tailwind guidance also supports mobile-first responsive variants; the browser source retains a fixed social-document canvas rather than pretending the exported PDF is an interactive responsive app.

## Architecture

```text
local synthetic run
  -> rendered map/chart evidence assets
  -> web/carousel.html + semantic visual tokens
  -> local Chrome print engine
  -> final 5-page PDF
```

The code is deliberately dependency-light. A failed package installation must not result in a fake claim that Magic UI, shadcn/ui, Flowbite, or Tailwind is installed. The design borrows their useful architecture decisions, then keeps the output reproducible with the fonts and browser already present on the machine.

## Design rules

- Type: `Segoe UI Variable Text` for narrative and numbers; `Cascadia Mono` only for paths and manifest identifiers.
- Scale: title 68–76 px, result 43 px, explanatory text 18–25 px. Do not allow a page to depend on 12 px prose.
- Evidence: every page contains a map, chart, or auditable visual from the local synthetic run.
- Color: navy carries context and uncertainty; cyan labels evidence; teal marks useful signal; coral marks constraints. Color never supplies the only meaning.
- Space: every page has a reserved bottom safe area for its boundary, question, or page number. No text is permitted to flow below it.
- Claims: the synthetic/no-real-site boundary is stated in the document, not buried in a repository disclaimer.

## Anti-patterns explicitly removed

- Small generic cards used as the primary explanation.
- Decorative visual effects without an explanatory role.
- An animation-first component pasted into a static PDF.
- Multiple UI libraries layered together just because they are available.
- A result percentage separated from the spatial evidence and its interpretation boundary.
- A statement that the visual artifact is a validation, engineering design, client outcome, assignment, completion, or payment.

## Tooling status

- GJC was attempted as a read-only critic but returned an OAuth-revoked 401.
- Gemini CLI was attempted in read-only plan mode but its individual Code Assist client returned `IneligibleTierError`; it requires migration to Antigravity.
- Neither failure was bypassed with credentials, retries, account modification, or secret exposure.
