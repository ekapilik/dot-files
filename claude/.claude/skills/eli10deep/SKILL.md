---
name: eli10deep
description: Generate a short LaTeX lecture PDF on a technical topic in the "ELI10 but go deep" style — plain-language intuition first, then real derivations, worked numeric examples, annotated matplotlib figures, and practical code. Use when the user says "/eli10deep <topic>" or asks for a lecture/explainer PDF like the savgol_lecture.pdf sample.
disable-model-invocation: true
---

Produces a single 6-10 page PDF: title + abstract + TOC, a fixed narrative arc, 3-5
matplotlib figures with in-plot callout annotations (not just plots — plots that point at
the thing to notice), real code, and a summary table. Style assets live alongside this file:
`template.tex` (fixed preamble/style, edit the body only) and `assets/mplstyle.py` (shared
figure look + `callout()` helper). Output goes to `~/dev/notes/learn/lectures/<topic-slug>/`.

## Setup (one-time per machine)

Check before running anything else:

```
which pdflatex latexmk
kpsewhich tcolorbox.sty titlesec.sty listings.sty
ls ~/.local/share/eli10deep-venv/bin/python
```

If any are missing:

```
sudo apt install -y texlive-latex-base texlive-latex-extra texlive-fonts-recommended texlive-pictures latexmk
python3 -m venv ~/.local/share/eli10deep-venv
~/.local/share/eli10deep-venv/bin/pip install matplotlib scipy numpy
```

`sudo` needs an interactive terminal — if you're an agent without one, ask the user to run
the apt line themselves (suggest they prefix it with `!` in Claude Code). The venv step needs
no sudo and you can run it yourself.

## 1. Scope the topic

Get a specific, narrow angle from the user, not a broad subject — "the Savitzky-Golay filter
for derivative estimation," not "signal processing." If they gave a broad subject, propose
one narrow angle back and confirm before writing anything. Pick a title + subtitle: main
title names the thing, subtitle names the specific angle (mirrors "The Savitzky-Golay
Filter: Estimating Derivatives of Noisy Signals").

## 2. Research to real depth

ELI10-deep means the plain-language explanation and the rigorous one are the *same*
explanation at different zoom levels, not two disconnected passes. Before writing, you must
be able to produce, from your own understanding:

- The one naive/obvious approach and exactly why it fails (a mechanism, not a vibe).
- A concrete worked example with real numbers or symbols worked through by hand (a 5-point
  case, a small matrix, a toy dataset) — if you can't derive one, you don't understand it
  deeply enough yet to write the lecture. Use Explore/WebSearch/Read as needed to get there.
- One honest caveat or limitation a practitioner would actually hit.
- A citable primary source if one exists (original paper, RFC, spec). If none exists or you
  can't verify one, omit the reference section rather than fabricate a citation.

## 3. Plan the arc

Fixed section shape (skip a numbered section only if it genuinely doesn't apply, don't
renumber around a skip):

1. **The problem** — concrete failure of the naive approach.
2. **The core idea** — a `keybox` one-sentence definition + one concrete analogy + a first
   intuition figure.
3. **Why/how it works** — derive the mechanism from scratch in the smallest real case, ending
   in a `keybox` with the actual formula/result, plus 2-3 remarks/gotchas.
4. **Comparison vs. baseline** — one figure, same conditions, both approaches overlaid.
5. **Main event** — the richest figure (2-3 approaches + ground truth), named observations,
   then the honest caveat.
6. **Choosing the parameters** — the 1-2 knobs that trade off against each other, a
   too-low/about-right/too-high figure, a rule of thumb.
7. **Alternate lens** — only if a genuinely different, illuminating view of the same
   tradeoff exists (time vs. frequency domain, geometric vs. algebraic). Omit otherwise.
8. **Practice** — a short runnable snippet in the reader's actual language/library, then a
   summary comparison table, then the reference line (only if verified).

## 4. Generate the figures first

Work in `~/dev/notes/learn/lectures/<topic-slug>/`. Copy `assets/mplstyle.py` into it. One
script per figure, run with `~/.local/share/eli10deep-venv/bin/python`, save each as a
vector PDF (`fig1_intuition.pdf`, `fig2_compare.pdf`, ...) via `mplstyle.save()`.

- Every figure needs at least one `callout()` pointing at the specific thing to notice — a
  bare plot is not an eli10deep figure.
- Leave headroom: set `ax.set_ylim` wider than the data range before placing a callout, or
  it collides with the title/legend (verified failure mode — the smoke test callout clipped
  the title when placed too close to the top of a tight axis).
- Use the shared palette from `mplstyle.py` (`NOISE`, `TRUTH`, `PRIMARY`, `BASELINE`) so
  color meaning stays consistent figure to figure within one lecture.

## 5. Write the body

Copy `template.tex` into the working directory. Edit only the body (title block through
`\end{document}`) — the preamble is the fixed house style, don't restyle colors/fonts/boxes
per topic. Fill in each section per the arc above. Keep prose ELI10: short sentences, name
the mechanism, no unexplained jargon before it's introduced.

## 6. Compile and verify

```
cd ~/dev/notes/learn/lectures/<topic-slug>/
latexmk -pdf -interaction=nonstopmode -halt-on-error <slug>.tex
```

On failure, read the tail of the `.log`, fix, recompile — don't guess blind. On success,
rasterize and actually look at every page before calling it done:

```
pdftoppm -png -r 100 <slug>.pdf page
```

Read each `page-N.png`. Check: callouts don't overlap axes/legends/titles, no figure
spilling off the page margin, TOC page numbers look sane, code listing isn't cut off. Fix
and recompile if anything looks wrong — don't report success from the `.log` alone.

## 7. Report

Give the user the final PDF path (`~/dev/notes/learn/lectures/<topic-slug>/<slug>.pdf`) and
page count. Don't open a viewer or publish anywhere without being asked.
