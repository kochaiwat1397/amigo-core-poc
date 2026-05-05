# AmIgo Executive Presentation Kit

Reusable presentation source for `AmIgo` executive decks.

Design intent:

- consulting-style editorial layout
- alternating light and dark slides
- dense proof-object panels instead of generic feature cards
- reusable helper modules for future strategy, architecture, and board decks

Structure:

- `slides/theme.mjs`: color, typography, and reusable layout helpers
- `slides/slide-*.mjs`: editable artifact-tool slide modules
- `output/`: generated PPTX deliverables

Reuse guidance:

- keep the visual system in `theme.mjs`
- create new decks by copying slide modules and swapping content, not by restyling from scratch
- prefer proof panels, scorecards, architecture rails, and sidebars over marketing-style layouts
