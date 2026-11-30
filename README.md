# Feedback to Roadmap

A Claude Skill that turns customer feedback into decisions three teams can act on:

| Team | Gets | Answers |
| --- | --- | --- |
| Product | `roadmap-memo.md` | What should we fix or build, and how sure are we? |
| Customer Education | `education-backlog.md` | What can the product already do that customers don't know about? |
| Customer Success | `at-risk.md` | Who looks likely to churn, and what should we do this week? |

It also writes `insights.md` (numbers and themes) and `testimonials.md` (consented, anonymous quotes).

## Why I built it

Most feedback reviews lump everything into "feature requests". In my experience running education programs, many complaints are really **education gaps**: the product can already do it, but customers don't know how. This skill separates the two, so Product doesn't build what already exists and Education knows exactly what to teach next.

## Privacy by default

Before any analysis, `scripts/redact.py` removes columns that look like names, emails or phone numbers, masks personal details inside free text, and gives each respondent an anonymous ID. The skill only quotes people who consented, and quotes them anonymously.

## Install

**Claude Code:** copy this folder into `~/.claude/skills/feedback-to-roadmap/` (or `.claude/skills/` inside a project).

**Claude.ai:** zip this folder and upload it in the Skills section of Claude's settings.

Then ask: *"Use the feedback-to-roadmap skill on survey.csv."*

Requirements: Python 3. Reading `.xlsx` files needs `pip install openpyxl`.

## Try it

`examples/sample-recruiting-tool-feedback.csv` holds 15 made-up responses for an AI recruiting tool. See `examples/README.md` for a prompt to run, and for real results from my own workshop.

## Files

```
SKILL.md                 the instructions Claude follows
scripts/redact.py        removes personal data before analysis
templates/roadmap-memo.md
examples/                made-up demo data and real summary results
```

## License

MIT
