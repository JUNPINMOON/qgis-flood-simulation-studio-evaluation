# Public reference-pattern study

## Method

The project uses [Crawl4AI](https://github.com/unclecode/crawl4ai) only against three small, public documentation pages: Magic UI's Bento Grid, shadcn/ui's theming guidance, and Flowbite Blocks. The local crawler checks `robots.txt`, allowlists only those hosts, fetches one page per host, and writes Markdown snapshots under ignored `tmp/crawl4ai/`.

It does not authenticate, deep crawl, download third-party assets, or copy third-party source code into this repository. The output is used to compare hierarchy, layout rhythms, and token vocabulary before making an original implementation.

## Extracted design patterns applied here

1. **Bento rhythm without the bento grid.** The useful lesson is varied emphasis and grouped evidence, not a uniform field of cards. The carousel gives its map/chart one dominant area and reserves the smaller rail only for parameters or limits.
2. **Semantic tokens over copied component CSS.** A small vocabulary (`ink`, `paper`, `cyan`, `teal`, `coral`) drives role, contrast, and boundaries. This follows the design-system idea without importing an unrelated app shell.
3. **Blocks are not a story by themselves.** Marketing/site blocks help scanability, but a technical PDF needs a causal sequence: assumption → trace → returned difference → decision boundary.
4. **Icons should label an action, not add novelty.** This source uses a signal dot, numbered manifest steps, border markers, and color-coded evidence labels rather than an icon set with no explanatory job.

## Re-run

```powershell
python .\scripts\crawl_design_references.py
```

If a host disallows the user agent in `robots.txt`, the script reports `SKIPPED` and writes nothing for that host.
