# Napkin Runbook

## Curation Rules
- Re-prioritize on every read.
- Keep recurring, high-value notes only.
- Max 10 items per category.
- Each item includes date + "Do instead".

## Client Work Guardrails (Highest Priority)
1. **[2026-12-12] Never invent business facts for a real client**
   Do instead: use only facts the user supplied (card, photos, their message); mark anything else `[CONFIRM: what, who answers]`. No made-up reviews, ratings, years, license numbers, phone numbers or placeholder testimonials.
2. **[2026-12-12] Reference photos can carry another company's branding**
   Do instead: inspect every supplied image for logos, slogans, apparel prints and equipment brands (e.g. Trane, "Comfort Today") and remove them or use the image only as a style reference.
3. **[2026-12-12] Never silently substitute missing real assets**
   Do instead: list the missing asset as a blocker and ask; label any illustrative imagery as illustrative on the page.
4. **[2026-12-12] Customer-home photos and video may show private items**
   Do instead: crop out shipping labels, addresses and personal belongings; remind the user to confirm the homeowner is OK with publication.

## Execution & Validation
1. **[2026-12-12] Never report a page as done without seeing it rendered**
   Do instead: serve locally and screenshot with Playwright at 1440 and 390 widths (and in Spanish for bilingual sites) and look at the images before publishing.
2. **[2026-12-12] Sandbox blocks cdnjs, cdn.tailwindcss.com and Higgsfield's CDN, so screenshots render unstyled**
   Do instead: `npm pack gsap@3.12.5` into the scratchpad and fulfill CDN requests via Playwright `page.route`; prefer plain CSS over the Tailwind CDN runtime.
3. **[2026-12-12] Artifact previews block media hosted on other sites**
   Do instead: publish images/video as artifact `files` (local paths), never remote CDN URLs.

## Shell & Environment
1. **[2026-12-12] Cloud sessions reset; hand-installed skills/plugins vanish**
   Do instead: install plugins with `--scope project` and keep project skills in `.claude/skills/` so they're committed.
2. **[2026-12-12] Shell expands `$1` inside double-quoted heredoc text (e.g. "$18K" became "8K")**
   Do instead: write prompts and copy containing `$` via a quoted heredoc (`<<'EOF'`) or the Write tool.
3. **[2026-12-12] ESM `import` ignores NODE_PATH for the global Playwright**
   Do instead: `createRequire(import.meta.url)` and require `/opt/node22/lib/node_modules/playwright`, or run CommonJS with `NODE_PATH=/opt/node22/lib/node_modules`.

## User Directives
1. **[2026-12-12] No em dashes in client-facing copy**
   Do instead: use periods, commas or colons.
2. **[2026-12-12] Bilingual (English/Spanish) clients get a full translation, not a "se habla español" tag**
   Do instead: translate every string, including form messages, and test the Spanish render.
