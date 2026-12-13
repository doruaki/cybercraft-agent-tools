# Fact-check a viral post

## Retrieve the source

- Apply this method when a user shares a third-party social or video link for investigation, including a bare link, or asks whether a post is true, exaggerated, or worth adopting.
- Retrieve the original post through an authorized route. Keep the author thread, quoted posts, and replies separate; judge the author's claims from the author thread.
- Trace quote and repost chains back to the root post or original article. Note what each hop added, dropped, or changed.
- Carry retrieval gaps (missing transcript, unavailable post, truncated thread) into the verdict instead of presenting the fetch as complete.

## Verify the load-bearing claims

- Extract the claims the verdict depends on, such as numbers, dates, prices, earnings, capabilities and availability. Skip decorative claims that would not change the user's decision.

- Check each load-bearing claim against a primary source such as official documentation, the named repository, a filing or the original dataset. Use search results to find sources, never as the verification itself.

- Mark each checked claim as verified, self-reported, contradicted or unverifiable, and name the source behind the mark. Treat screenshots and dashboards inside the post as self-reported until the underlying data is visible.

- Split revenue from profit and gross figures from net figures whenever money is claimed. Name which one the post actually shows and which one its headline implies.

- Recompute cost and savings claims under the pricing model the user actually uses, such as a flat-rate plan, and show the list-price version beside it when the two differ.

- Stop searching when another source is unlikely to change the verdict. Name what remains unverified and why it could not be checked.

## Score on a fixed rubric

- Score evidence, accuracy and fit separately, each from 0 to 100. Evidence rates how well primary sources support the load-bearing claims, accuracy rates how faithfully the headline matches the verified facts, and fit rates how well the claim serves the user's setup and goals.

- Report the overall score as the mean of evidence and accuracy, rounded to the nearest point, with fit shown beside it. Keep fit out of the overall score so usefulness never inflates truth.

- Anchor evidence and accuracy with the same bands every time. Scores from 85 to 100 mean primary sources confirm the headline, 70 to 84 mean the core holds with material caveats, 50 to 69 mean key numbers stay self-reported, and below 50 means the claim is contradicted or unverifiable.

- Cap evidence at 49 when the author withholds the method or data needed to check the headline claim. Say that the cap applied and what disclosure would lift it.

- Name the inflated part in plain words, such as the exact number, date or capability that overstates the verified fact. Give the verified replacement figure when one exists.

## Land the verdict

- Read the user's recorded setup, constraints and current projects before you judge fit. Judge fit against that record rather than against a generic reader.

- Separate the truth verdict from any recommendation to adopt a tool, skill or method the post promotes. Adoption needs its own audit and the user's explicit approval before installs, dependency changes or purchases.

- Offer one next step sized to the stakes, such as ignore, watch, audit or trial. Say what the step would prove and what it would cost in time or money.

- Present the overall score first, then the three sub-scores, then the verified and inflated parts, then fit and the next step. Keep the same order every time so scores stay comparable across posts.


## Websites

- [GitHub](https://github.com/) for verifying that a named repository, release or skill pack exists. Carry the exact repository name or release tag into the source page and verify the release date, license and recent activity there.

- [Hugging Face](https://huggingface.co/) for verifying model claims such as weights, license and size. Carry the exact model identifier to the source page and verify the model card, files and last modification date there.

## Alternatives for better results

- Follow one more hop of the quote chain when a number changes between hops. The hop where it changed usually identifies the inflated part.

- Recompute a money claim both ways when the post mixes revenue with profit or list price with plan price. Present both results so the user sees which assumption drives the headline.

- Check the author's earlier posts and corrections when the claim rests on the author's own results. A record of silent edits lowers evidence, and a record of corrections raises it.

- Trial a promoted tool on a harmless local task before recommending adoption, once the user approves the trial. A small real run settles capability claims that documentation cannot.
