# Design

## Source of truth
- Status: Active
- Last refreshed: 2026-07-23
- Primary product surfaces:
  - `web/carousel.html`
  - `web/carousel.css`
  - `scripts/export_carousel_v5.ps1`
  - `docs/design-reboot.md`
  - `README.md`
- Evidence reviewed:
  - Current browser-first carousel source and export path
  - Existing PDF renders and local assets in `web/public/assets`
  - Official shadcn/ui, Magic UI, Flowbite, and Tailwind CSS documentation

## Brand
- Personality:
  - Evidence-led
  - Calm, technical, and credible
  - Opinionated enough to feel designed, not templated
- Trust signals:
  - One real local-run visual per page
  - Explicit synthetic-case and no-validation boundaries
  - Reproducible local export path
  - Stable document title and Git-linked source
- Avoid:
  - Generic dashboard-card decks
  - Decorative motion in the final PDF
  - Claims of calibration, certification, capacity, or client outcome
  - Mixed UI kits or ad hoc component conventions

## Product goals
- Goals:
  - Turn the synthetic QGIS evaluation into a premium public carousel and supporting design system
  - Make the evidence trail easy to follow for a first-time reader
  - Keep the artifact dependency-light and locally reproducible
  - Preserve a strict boundary between screening visuals and validated engineering claims
- Non-goals:
  - LinkedIn posting automation
  - Interactive web app behavior inside the exported PDF
  - Scientific validation of the flood model
  - Public use of private or client data
- Success signals:
  - The PDF feels deliberate and editorial, not report-like
  - Each page contains one large visual anchor and one narrow interpretation boundary
  - The export can be reproduced locally without hosted infrastructure

## Personas and jobs
- Primary personas:
  - GIS and water-resources practitioners
  - Technical reviewers
  - Potential clients or collaborators scanning for credibility
- User jobs:
  - See what changed in a controlled synthetic scenario
  - Judge whether the screening result is worth a deeper investigation
  - Verify that the artifact is honest about its limits
- Key contexts of use:
  - LinkedIn carousel PDF
  - Git-linked public repository
  - Local review and iteration in Chrome/Poppler

## Information architecture
- Primary navigation:
  - Linear 5-page carousel
- Core routes/screens:
  - Page 1: comparison hero
  - Page 2: experiment setup
  - Page 3: evidence trail
  - Page 4: returned delta
  - Page 5: decision aid and limits
- Content hierarchy:
  - Top line and eyebrow
  - One dominant headline
  - One visual anchor
  - One interpretation boundary
  - One closing question or action

## Design principles
- Principle 1:
  - Evidence first, decoration second
- Principle 2:
  - One page, one point, one large visual
- Principle 3:
  - Use semantic tokens and reusable primitives instead of hard-coded one-off styling
- Tradeoffs:
  - The PDF should feel premium, but not so elaborate that it stops exporting reliably

## Visual language
- Color:
  - Navy and ink for context and trust
  - Cyan and teal for evidence, process, and success signals
  - Coral for limits, caution, and non-evidence boundaries
  - Light paper backgrounds for comparison and readability
- Typography:
  - Use embedded system fonts for reliability
  - Prefer large display-scale headlines
  - Keep explanatory text large enough to read in a carousel, not a slide deck thumbnail
- Spacing/layout rhythm:
  - Wide margins
  - Large visual blocks
  - Clear safe area near the footer
  - Strong vertical separation between headline, evidence, and limits
- Shape/radius/elevation:
  - Rounded cards and clean panels
  - Subtle shadows and borders
  - Glass-like surfaces only when they support clarity
- Motion:
  - None in the exported PDF
  - Any motion-inspired language must become static structure in print
- Imagery/iconography:
  - Real local-run maps, charts, and manifests
  - Small structural icons are acceptable if they support scanning

## Components
- Existing components to reuse:
  - Hero comparison panel
  - Setup diagram
  - Evidence board
  - Delta chart and spatial map
  - Decision question card
- New/changed components:
  - Tokenized page shells
  - Reusable eyebrow/topline/footnote primitives
  - Premium stat cards with stronger hierarchy
  - Interpretation callouts that are visually distinct from evidence cards
- Variants and states:
  - Dark, light, and ink pages
  - Strong, warning, and neutral callouts
  - Wide and split visual layouts
- Token/component ownership:
  - Semantic CSS variables own color and spacing
  - Page-level classes own composition
  - Generated assets own the visual evidence

## Accessibility
- Target standard:
  - High readability and clear contrast in print and on screen
- Keyboard/focus behavior:
  - Not a primary requirement for the exported PDF
  - Should still remain sensible in the browser preview
- Contrast/readability:
  - Avoid low-contrast body text on light or dark panels
  - Keep captions and footnotes legible at PDF thumbnail size
- Screen-reader semantics:
  - Use meaningful headings, figures, and alt text in HTML source
- Reduced motion and sensory considerations:
  - No reliance on motion for meaning

## Responsive behavior
- Supported breakpoints/devices:
  - Fixed 4:5 social-document canvas for the PDF output
  - Browser preview should remain readable on desktop
- Layout adaptations:
  - The source may use CSS grid and fluid sizing, but the exported artifact is fixed size
- Touch/hover differences:
  - Not part of the printed artifact

## Interaction states
- Loading:
  - Not applicable to the PDF
- Empty:
  - Never ship an evidence page without a visual anchor
- Error:
  - Build failures should stop export rather than silently degrade
- Success:
  - PDF renders cleanly with embedded fonts and no clipped text
- Disabled:
  - Non-applicable
- Offline/slow network, if applicable:
  - The workflow must still succeed offline once the local assets exist

## Content voice
- Tone:
  - Measured
  - Technical
  - Honest about limits
- Terminology:
  - Use screening, synthetic, and comparison language consistently
  - Avoid validation language unless independent evidence exists
- Microcopy rules:
  - Every claim should have a boundary nearby
  - Prefer short, declarative sentences
  - Do not overexplain the model as if it were calibrated

## Implementation constraints
- Framework/styling system:
  - Plain HTML/CSS for the public carousel source
  - No required runtime JS for the exported PDF
- Design-token constraints:
  - Use semantic CSS custom properties inspired by Tailwind/shadcn theming
  - Keep component structure reusable without importing a full UI kit
- Performance constraints:
  - Fast local export
  - No hosted service dependency for PDF generation
- Compatibility constraints:
  - Chrome print-to-PDF
  - Poppler render verification
  - Windows local fonts and filesystem paths
- Test/screenshot expectations:
  - Render each page after export
  - Inspect for clipping, font substitution, and claim drift

## Open questions
- [ ] Should the public Git link point to a new repository or an existing one?
- [ ] Should the carousel remain strictly 5 pages, or can a 6th page be added for a stronger evidence summary?
- [ ] Should the final visual language lean more editorial or more technical-dashboard?
