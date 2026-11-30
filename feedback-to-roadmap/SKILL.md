---
name: feedback-to-roadmap
description: Turn customer feedback (surveys, NPS comments, support tickets, interview notes) into a privacy-safe insights report, a roadmap memo for Product, an education backlog, and an at-risk list for Customer Success. Use when someone shares a feedback file or pasted responses and asks what customers are saying, what to fix, or what to build or teach next.
---

# Feedback to Roadmap

Turn raw customer feedback into decisions three teams can act on:

- **Product:** what to fix or build, with evidence.
- **Education:** what customers don't know how to do yet.
- **Customer Success:** who looks at risk, and why.

Work through the steps in order. Show the person the privacy summary (step 1) before you analyse anything.

## Step 1: Privacy first

Never read, quote or write personal data you don't need.

1. If the feedback is a file (.csv, .xlsx, .tsv), run the redaction script before anything else:
   ```
   python scripts/redact.py <input-file> --out feedback-clean.csv
   ```
   It drops columns that look like names, emails, phones or addresses. It masks emails, phone numbers and URLs inside free text, and prints what it removed. Work only from `feedback-clean.csv` after that.
2. If the feedback is pasted text, mask emails, phone numbers and full names yourself before you continue.
3. Find a consent column if there is one (for example "May we use your feedback as a testimonial"). Only quote people who said yes. Quote everyone anonymously ("Customer, Apr 2026"), even if they allowed their name, unless the person running the skill says otherwise.
4. Tell the person what was removed, and how many responses are consented for quotes.

Never commit or share the original file. Remind the person of this if they mention GitHub.

## Step 2: Profile the data

- Count the responses and give the date range.
- Sort the columns into three kinds: **ratings** (scales, yes/no, multiple choice), **free text** and **metadata** (dates, plan, segment).
- For every rating question, give counts and the share, with `n` shown every time ("11 of 21, 52%"). Split multi-select answers on commas before counting.
- Never round a small sample into a big claim. Under 30 responses, say "small sample" once in the summary.

## Step 3: Find themes in the free text

1. Read every free-text answer. Give each one 1 to 3 short codes (for example "pace too fast", "wants finance depth", "loved role-play").
2. Group the codes into 4 to 8 themes. Count how many responses mention each theme.
3. For each theme, pick 1 or 2 short consented quotes that show it best.
4. Tag each theme with one **owner**:
   - **Product gap:** the product can't do it, or does it badly.
   - **Education gap:** the product can do it, but customers don't know how or why.
   - **Experience gap:** onboarding, pace, communication, support.
   - **Praise:** what to protect and repeat.

Don't treat education gaps as product requests. "I wish it could do X" when it already can is an education gap. This split is the most valuable part of the report.

## Step 4: Score and prioritise

For every product gap and education gap, score:

- **Reach:** how many responses mention it (the count from step 3).
- **Severity:** 1 to 3 (1 = nice to have, 3 = blocks value or drives churn).
- **Evidence strength:** low, medium or high (one vague comment is low; repeated, specific comments are high).

Rank by reach × severity, and note evidence strength next to each item. Say plainly that this ranking is your judgement on top of the counts.

## Step 5: At-risk signals (only if the data supports it)

Only if the data has an account or user identifier plus a signal (low score, "not using", "considering cancelling", no tools adopted), list at-risk respondents by their anonymous ID with the signal and a suggested next action (a lesson, a check-in or a fix). If there are no identifiers, skip this step and say why.

## Step 6: Write the outputs

Create these files (templates are in `templates/`):

1. **insights.md:** headline numbers, themes table (theme, owner, count, quote), what customers praise, small-sample warning if needed.
2. **roadmap-memo.md:** a one-page memo for Product, following `templates/roadmap-memo.md`. Top 3 to 5 items, each with problem, evidence (counts plus quote), suggested change, and confidence.
3. **education-backlog.md:** each education gap as a lesson idea, with a learning goal, a format (video, guide, office hours, in-product tip) and where it sits in a 101/201/301 path.
4. **at-risk.md:** only if step 5 ran.
5. **testimonials.md:** the 5 strongest consented quotes, anonymous.

## Rules

- Every number comes from the data, with the count shown. Never invent figures, quotes or customers.
- Keep facts and interpretation separate. Use "customers said" for facts and "this suggests" for your reading.
- Plain English, short sentences. No jargon the reader would need to look up.
- If the feedback contradicts a claim the person makes elsewhere (for example a satisfaction figure on their CV), point it out kindly.
