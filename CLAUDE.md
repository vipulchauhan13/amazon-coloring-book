# Coloring book business - working repository

This repository is the single home for the coloring book business trial: all working files and all memory live here. It is separate from the `ai-legal-tax-firm` repository; nothing about that firm's client belongs in this one.

## Memory

- `memory/MEMORY.md` is the running memory. Read it first in every session.
- Record there what a later session would otherwise have to ask again: decisions the owner made (with the date and their words), standing preferences, and pointers to accounts or tools in use. Do not record passwords, keys or payment details.

## Writing rule

- Never use the em dash character (U+2014) anywhere: not in replies to the owner, book text, titles, the listing, or files in this repository. The owner's instruction on 2026-12-15: "do not use this character at all okay ... never". Use a colon, comma, full stop or brackets instead.

## Saving

Cloud sessions are temporary. Anything not committed and pushed is lost when the session ends.

- Commit and push to `main` at the end of each piece of work and whenever memory changes, then say in one line that it was saved or that the push failed.
- Keep this repository private.

## Current state

- Business: a test of whether an AI-made children's colouring book can sell as a paperback on Amazon KDP. Print quality and KDP's file rules matter more than speed.
- The owner's full brief and production steps are in `brief.md`. Follow its steps in order and stop at each approval point.
- Image method (changed by the owner on 2026-12-15): no Everygen. The owner said: "You don't have to use any Everygen connector use your own claude and anthorpic models to do the job". Anthropic has no image-generation model, so Claude draws every page as vector line art in code. This replaces the brief's "don't draw the pages yourself with code or SVG" and its credit budget.
- How pages are drawn: `tools/kit.py` holds the shared style (750 x 1000 canvas, one line weight, shared eyes, cheeks and mouths). Each page is a script in `pages/` that writes `art/pNN.svg` and a preview in `preview/pNN.png`. Reuse the kit for every page so the book looks like one artist drew it. Needs `pip install cairosvg pymupdf`.
- Not set by the owner yet: the name for the title and copyright pages. Do not guess it.
