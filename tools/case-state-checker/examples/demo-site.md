# Demo site case state

Fictional example. No real client, person, or project is described.

case_id: demo-site
updated_at: 2026-01-15T10:00:00+09:00
last_primary_check: 2026-01-15

## FACT
- The preview returned HTTP 200 for the home page. #case-demo-site src=preview-check-20260115

## USER
- The owner wants the contact form kept simple. #case-demo-site src=owner-message-20260114

## REPORT
- The builder reported that the form layout was finished. #case-demo-site src=builder-report-20260115

## UNCONFIRMED
- Whether the production form delivers mail is not verified yet. #case-demo-site src=preview-check-20260115

## DECISION
- Publish only after a real delivery test passes. #case-demo-site src=owner-decision-20260115

## AI_JUDGMENT
- The layout is ready, but delivery is the remaining risk. status=active; actor=reviewer; scope=launch; excludes=pricing; basis=preview; reevaluate=delivery-test #case-demo-site src=review-20260115

## CONSTRAINTS
- Do not publish before the owner's explicit approval. #case-demo-site src=owner-decision-20260115
