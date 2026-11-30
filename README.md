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

New to GitHub? You don't need a GitHub account or any coding to use this skill. Follow Option A.

### Option A: Claude app (desktop or claude.ai), no coding

You need a Claude plan that includes Skills.

**1. Download the ready-made zip**

1. In the file list at the top of this page, click `feedback-to-roadmap.zip`.
2. Click the **Download** button (the down-arrow icon on the right).

Don't use the green **Code** button's "Download ZIP". That zip has the wrong folder name and won't upload.

**2. Upload it to Claude**

1. Open Claude and go to **Settings**.
2. Find **Skills**. In some versions it's under **Capabilities**.
3. Turn on code execution if it's off. The skill uses it to remove personal data before the analysis.
4. Click **Upload skill** and choose `feedback-to-roadmap.zip`.
5. Check that **feedback-to-roadmap** appears in your list and is switched on.

**3. Use it**

1. Start a new chat.
2. Attach your feedback file (.csv or .xlsx).
3. Type: *"Use the feedback-to-roadmap skill on this file."*

Claude first shows you what personal data it removed, then writes the reports.

### Option B: Claude Code

1. Download `feedback-to-roadmap.zip` as in step 1 above and unzip it, or run `git clone` on this repo.
2. Move the `feedback-to-roadmap` folder into `~/.claude/skills/`. To use it in one project only, put it in that project's `.claude/skills/` folder instead.
3. Start Claude Code and ask: *"Use the feedback-to-roadmap skill on survey.csv."*

Requirements: Python 3. Reading `.xlsx` files also needs `pip install openpyxl`.

### Troubleshooting

- **Upload rejected:** make sure you downloaded `feedback-to-roadmap.zip` from the file list, not "Download ZIP" from the green **Code** button.
- **Claude doesn't use the skill:** check that it's switched on in Settings, and name it in your message ("use the feedback-to-roadmap skill").
- **Can't read .xlsx:** save the spreadsheet as .csv and try again.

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
