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
- The owner's original brief is in `brief.md`. Two parts of it were later changed by the owner (see the next two points).
- Image method (changed by the owner on 2026-12-15): no Everygen. The owner said: "You don't have to use any Everygen connector use your own claude and anthorpic models to do the job". Anthropic has no image-generation model, so Claude draws every page as vector line art in code. No credits are involved.
- Approvals (2026-12-15): the owner waived the step-by-step approvals. On the title: "any, we need to try, learn adapt and optimize until it works". On the style: "create the best selling style". On markets: "we should have it available in all markets possible no?".
- Book 1 is built: *Little Paws, Big Days: A Cute Baby Animal Coloring Book for Kids Ages 3-8*, 20 drawings, 44 pages. `output/interior.pdf` and `output/cover.pdf` pass every check in `tools/check_pdf.py`. Nothing has been uploaded to KDP; only the owner can do that.
- Pen name: Indigo Quill, chosen by the owner on 2026-12-15 ("use this one: Indigo Quill"). It is in `book.json` and on the title page, copyright page and cover.
- KDP: the owner has no KDP account yet (2026-12-15: "I don't have anything setup there"). `kdp-setup.md` is the step-by-step guide with every field value. Only the owner can create the account and upload.

## How the book is made

- `tools/kit.py`: the shared style (750 x 1000 canvas, one line weight of 7, shared eyes, cheeks, mouths and props). Every page uses it so the book looks like one artist drew it.
- `pages/pNN_name.py`: one script per drawing; writes `art/pNN.svg` and `preview/pNN.png`.
- `book.json`: title, subtitle, author, page order, and which two pages show on the back cover.
- `python3 tools/build_interior.py [--draft]`, `python3 tools/build_cover.py [--draft]`, `python3 tools/check_pdf.py [--draft]`: build and verify the print files in `output/`.
- `listing.md`: title, description, keywords, categories and KDP setup notes.
- Needs `pip install cairosvg pymupdf pillow`. Fonts are in `fonts/` (Fredoka, SIL Open Font Licence).
