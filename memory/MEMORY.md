# Memory

## Decisions

- 2026-12-15: The owner asked to try out a business and to keep all memory and working files in a GitHub repository separate from the legal and tax firm. They chose a new private repository, starting empty, named `amazon-coloring-book`, and created it themselves.

- 2026-12-15: The owner described the business: testing whether an AI-made children's colouring book can sell on Amazon KDP as a paperback. Their brief is saved in `brief.md`.

- 2026-12-15: The owner dropped Everygen: "You don't have to use any Everygen connector use your own claude and anthorpic models to do the job". Claude now draws the pages itself as vector line art in code (see `CLAUDE.md`). No credits are involved.

- 2026-12-15: Standing preference: never use the em dash character (U+2014), anywhere. Owner's words: "do not use this character at all okay ... never".

- 2026-12-15: The owner waived the approval gates and delegated title and style: "any, we need to try, learn adapt and optimize until it works"; "create the best selling style". Claude chose the title *Little Paws, Big Days* (the "Busy..." options were too close to the existing "My Busy Baby Animals Coloring Book" series), US spelling "coloring", and a bolder line.
- 2026-12-15: The owner wants the book available in all Amazon marketplaces: "we should have it available in all markets possible no?".

- 2026-12-16: The owner created their KDP account and finished its setup ("payment and tax setup is done"). Next: create the paperback using `kdp-setup.md` Part 2, then record the price, the publish date and the listing link here.

- 2026-12-17: The owner plans a YouTube channel named Indigo Quill. In `brand/`: two profile pictures (mascot: bunny with a gold quill; emblem: quill only) and a 2560 x 1440 YouTube banner, built by `tools/build_avatar.py` and `tools/build_banner.py`. Not yet decided by the owner: which profile picture, and what the channel will show.

## Open

- 2026-12-15: Pen name decided by the owner: "use this one: Indigo Quill". Final files are built with it.
- 2026-12-15: The owner asked to start with Amazon KDP and has no account. Claude wrote `kdp-setup.md`. Waiting for the owner to create the account (identity, bank, tax) and upload. Next useful step after that: record the live listing link and price here, then watch sales.
- Known weak spots in book 1 if it is revised: p06 slide chute has a small kink behind the ladder; p19 squirrel's face reads a little like a cat; p18 giraffe's face reads a little like a calf; p12 monkey has thinner limbs than other pages. The overall style is flatter than image-model art; that is the first thing to change if the book does not sell.
- Evidence for "what sells" is thin (vendor blogs only). Treat sales data from the live listing as the real test.
