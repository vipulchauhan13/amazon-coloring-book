# Coloring book business - working repository

This repository is the single home for the coloring book business trial: all working files and all memory live here. It is separate from the `ai-legal-tax-firm` repository; nothing about that firm's client belongs in this one.

## Memory

- `memory/MEMORY.md` is the running memory. Read it first in every session.
- Record there what a later session would otherwise have to ask again: decisions the owner made (with the date and their words), standing preferences, and pointers to accounts or tools in use. Do not record passwords, keys or payment details.

## Saving

Cloud sessions are temporary. Anything not committed and pushed is lost when the session ends.

- Commit and push to `main` at the end of each piece of work and whenever memory changes, then say in one line that it was saved or that the push failed.
- Keep this repository private.

## Current state

- Business: a test of whether an AI-made children's colouring book can sell as a paperback on Amazon KDP. Print quality and KDP's file rules matter more than speed.
- The owner's full brief and production steps are in `brief.md`. Follow its steps in order and stop at each approval point.
- All image generation goes through the Everygen connector. Do not draw pages with code or SVG.
- Not set by the owner yet: the name for the title and copyright pages, and the Everygen credit budget. Do not guess either.
