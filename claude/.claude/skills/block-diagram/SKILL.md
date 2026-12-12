---
name: block-diagram
description: Build an interactive, layered functional block diagram of a firmware/software system as a single-file HTML artifact. Every block is clickable and shows rate/execution context, origin, interfaces, notes, what library/SDK it is built on (or "custom"), and commit-pinned permalinks to the code. Use when asked for a block diagram, architecture map, or "show how X is structured" for a codebase or branch.
---

# Interactive linked block diagram

Output: one self-contained HTML file published with the Artifact tool. Build it to the page contract below; if a previous diagram exists, copy it and replace the data.

Follow the user's global rules: no trailing summary, concise reply.

## Process

1. **Read the code first, only show what exists.** README, docs, then sources. Never invent blocks. Anything not read from code is marked unconfirmed (dashed grey) with a note saying what was and was not read. If the brief names something absent, keep the block under the real name and say so in its notes and in the reply.
2. **Pin the commit.** `git fetch origin <branch>`, then `SHA=$(git rev-parse FETCH_HEAD)`. Re-fetch before linking: branches move. Extract the relevant trees with `git archive FETCH_HEAD <paths> | tar -x -C <scratchpad>/at_sha` and take every line number from that tree, never from memory or an older checkout.
   - The project may be a subdirectory of the git root: git pathspecs are CWD-relative. Use `:/path` or `git -C <root>`.
3. **Per block, gather:** title, one-line subtitle, rate/execution context, what it does, interfaces, notes (limits, constants, gotchas, with the real values from code), origin class, "built on", and 3-8 code links.
4. **Layout:** bands top to bottom (e.g. transport and services / core logic / hardware or platform), each tinted, with a labelled interface strip between bands listing the real signals crossing. Sub-groups inside a band. Mark hard-real-time blocks with the `rt` flag (shows HARD RT). Put rate and execution context in sub-group headers, and correct any misleading assumption the brief makes (e.g. a "1 kHz loop" that actually runs inside a faster ISR via a divider).
5. **Colour by origin:** teal = shared library, amber = specific to this component, dashed grey = unconfirmed. Legend in the header.
6. **"Built on" row:** name the internal lib (path) and the vendor SDK/driver underneath; or write "Totally custom". Check build deps and includes, don't guess. Vendor pieces that are not in the repo are called out explicitly.
7. **Permalinks:** `https://github.com/<org>/<repo>/blob/<SHA>/<path>#L<a>-L<b>`. Entries are `[label, path, "L52-54"]`; the page converts to `#L52-L54`. Prefer anchoring on the declaration (class, function, constant block) over file headers. Footer links the commit and states line numbers match that commit only.
8. **Validate before publishing:** script that parses all link entries, checks each path exists in the SHA tree and each end line <= file length; `node --check` the inline script. Files outside the extracted tree need a `git ls-tree` / `git show | wc -l` check.
9. **Publish** via Artifact (icon `diagram`, title = a 2-4 word name, one-sentence description). Updates: same file path, no icon. Do the one-pass render check in Gotchas.

## Detail-panel layout (pipeline-style diagrams)

Selecting a block shows these sections, in order:
- **INPUTS**: real variable/topic/field names, shape/units, and a link to the interface definition (message schema, IDL, config file) where one exists.
- **OPERATION**: ordered steps of what the block does, with real code names.
- **OUTPUTS**: same as inputs. Where a step produces a quantity, give it a math symbol (LaTeX). Large message types get a link to the definition, not a field dump.
- **NOTES**: constants, limits, gotchas, with LaTeX for any math.
- **BUILT ON** and **CODE** permalinks.

## Extra tabs (when the brief is about a runtime pipeline)

- **I/O tab**: exact keys from code with shape, scaling, history; reuse those keys everywhere else in the page.
- **Parameters tab**: every value that must match between two sides of a boundary (e.g. training vs runtime, producer vs consumer), exact values read from config, each with symbol, source link, and a must-match / should-match / n/a tag.
- **State machine tab**: SVG state diagram (reachable vs unreachable/unimplemented states dashed) plus a transitions table with code links. Flag dead states and invalid commands found in code.

## Math (KaTeX)

- Load KaTeX JS from cdnjs, no CSS: `katex.render(tex, el, {throwOnError:false, strict:'ignore', output:'mathml'})`.
- The page MUST start with `<!doctype html>`; without it KaTeX throws in quirks mode and raw `$...$` shows.
- Render `$..$` inline and `$$..$$` display via one `rich()` helper used for every text field.

## Page contract

- Fonts IBM Plex Sans Condensed + IBM Plex Mono (Google Fonts), no other JS libraries.
- All colours are CSS tokens on `:root`, dark theme redefined under `prefers-color-scheme` (guarded `:root:not([data-theme="light"])`) and `:root[data-theme="dark"]`; `body` has explicit background; bands tinted.
- Phone width: bands stack via `auto-fit` grids, no horizontal scroll, 16px gutters with safe-area `max()`.
- Click-to-select detail panel under the diagram. Deep links: button `id` = block id, `location.hash` read on load and on `hashchange` (plain `#token` only).
- Data lives in JS objects: `B` (block data: `t` title, `s` subtitle, `o` origin `shared|local|tbc`, `where`, `rt`, `d:{Does,Interfaces,Notes}`), `X` (`lib` text + `code` links per block), `L` (which block ids go in which grid). Rendering uses `textContent` only.
- Technical diagram, no hero section.

## Gotchas

- Render failures show as a blank page with only header/tabs. After building, run headless Chrome `--dump-dom --enable-logging=stderr` and grep for `Uncaught`; check each tab hash for multi-tab pages. Common cause: a helper expecting an array given a string.
- Distinguish the nominal path from fallbacks, legacy paths and dead code; mark unreachable states/commands rather than drawing them as live.
- The tip of an in-flight branch changes between turns. Re-derive line numbers after every fetch.
- Verify constants (limits, pins, rates) in code at the pinned SHA before putting them in a block.
- Do not claim a library is absent beyond what build files/includes show.
- The artifact is private by default; tell the user it needs sharing for others.
