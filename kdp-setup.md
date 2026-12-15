# KDP setup guide for book 1

Checked against Amazon's KDP help pages on 2026-12-15. Links are at the end. Anything marked "from memory" was not on the pages read and should be confirmed on screen.

Claude cannot create the account or upload the book. It needs your identity, bank and tax details, and only you can agree to Amazon's terms.

## Part 1: create the KDP account (one time)

| Step | Where | What to enter |
|---|---|---|
| 1. Sign up | kdp.amazon.com, "Sign up" | Use an existing Amazon login or create one (name, email, password) |
| 2. Account details | Your Account | Business type (individual or corporation), your LEGAL name, mailing address. Do not put the pen name here: KDP pays and issues tax forms under this name |
| 3. Identity check | KDP may ask after step 2 | A government photo ID. The exact accepted documents were not on the pages read |
| 4. Getting paid | Your Account, Getting Paid | Turn on two-step verification, then "Add a bank account". The account holder name must match the bank's records |
| 5. Tax information | Your Account, Tax Information, "Complete Tax Profile" | Your taxpayer identification number. KDP will not let you publish until this is accepted |

On step 5: which tax ID to give and whether a tax treaty applies depends on your country of residence. That is a tax question and this guide does not answer it.

## Part 2: create the paperback

Bookshelf, "+ Create", choose Paperback. Copy these values.

### Book details

| Field | Value |
|---|---|
| Language | English |
| Book title | Little Paws, Big Days |
| Subtitle | A Cute Baby Animal Coloring Book for Kids Ages 3-8 |
| Series | leave empty |
| Author | First name: Indigo. Last name: Quill. This cannot be changed after publishing |
| Description | paste from `listing.md` |
| Publishing rights | "I own the copyright and hold the necessary publishing rights" (wording from memory) |
| Keywords | the seven phrases in `listing.md` |
| Categories | the two in `listing.md`; confirm the names in the picker |
| Low-content book box | leave UNTICKED. KDP lists coloring books as "Not Generally Low-Content" |
| Reading age | 3 to 8 (field from memory) |
| Sexually explicit content | No (field from memory) |
| AI-generated content | Yes, for text, cover images and interior images. Tool: Claude |

### Content

| Field | Value |
|---|---|
| ISBN | "Get a free KDP ISBN". It can only be used on KDP |
| Ink and paper | Black and white interior, white paper (from memory) |
| Trim size | 8.5 x 11 in |
| Bleed | No bleed |
| Cover finish | Matte or glossy, your choice; glossy is common for children's books |
| Manuscript | upload `output/interior.pdf` |
| Cover | "Upload a cover you already have", then `output/cover.pdf` |
| Preview | open the Previewer and look at every page before continuing |

### Rights and pricing

| Field | Value |
|---|---|
| Territories | All territories |
| Primary marketplace | Amazon.com |
| Expanded Distribution | leave off for the test |
| List price | see Part 3 |

Then press publish. KDP says review "might take 3-4 weeks" for low-content and activity books.

## Part 3: price and what you earn

Royalty = rate x list price, minus printing cost. The rate is 60% at 9.99 USD or more and 50% below that. Printing cost for a 44-page black-ink paperback on Amazon.com is 2.84 USD at large trim (8.5 x 11 in counting as large trim is from memory) or 2.30 USD at regular trim.

| List price (USD) | Rate | You earn per sale at 2.84 printing cost |
|---|---|---|
| 5.99 | 50% | 0.16 |
| 6.99 | 50% | 0.66 |
| 7.99 | 50% | 1.16 |
| 8.99 | 50% | 1.66 |
| 9.99 | 60% | 3.15 |

These exclude any tax withheld and any advertising spend. KDP's price screen shows the exact figure for each marketplace before you publish.

Claude's suggestion, as a judgement and not a fact: start at 7.99. A 192-page competitor from a large publisher lists at 8.99, so a 20-picture book will struggle at 9.99.

## Part 4: where it will be sold

KDP supports paperback sales on 14 Amazon stores: com, co.uk, de, fr, it, es, nl, ie, com.be, ca, com.au, co.jp, pl, se. It does not support paperbacks on the Brazil, India or Mexico stores.

## Open questions this guide does not settle

- Whether artwork made by an AI is protected by copyright differs by country and is a legal question. It does not stop you publishing.
- Tax on royalties, and the tax interview answers, depend on your country.

## Sources

- Create a KDP Account: https://kdp.amazon.com/en_US/help/topic/G200620010
- Low-Content Books: https://kdp.amazon.com/en_US/help/topic/GGE5T76TWKA85DJM
- Get an ISBN: https://kdp.amazon.com/en_US/help/topic/GTJ8LBXL6Z4WV5QX
- Create a Book: https://kdp.amazon.com/en_US/help/topic/G202172740
- Paperback Printing Cost: https://kdp.amazon.com/en_US/help/topic/G201834340
- Paperback Royalty: https://kdp.amazon.com/en_US/help/topic/G201834330
- Content Guidelines (AI content): https://kdp.amazon.com/en_US/help/topic/G200672390
- Authors and Contributors (pen names): https://kdp.amazon.com/en_US/help/topic/G2BWJN2BY98T5PV2
