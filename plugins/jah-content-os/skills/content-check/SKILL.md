---
name: content-check
description: Read-only health check of the content folder. Finds brand files that still say TO DO, pieces in the wrong place, ideas with no pillar, posts with no numbers and keys saved by mistake. Changes nothing. Use for "check my content folder", "is my folder OK", "what is missing" or "what should I do next".
---

# Check the content folder

Only read, list and search. Create, change, move and delete nothing. If the owner wants a fix, give the report first and wait for a yes.

If this folder has no `brand/` and no `pipeline/`, stop. Say: "Open your `content` folder in Claude, then ask again."

## Check these

| # | Check | It passes when |
|---|---|---|
| 1 | Brand | `AGENTS.md` (the Business line), `my-rules.md`, `brand/audience.md`, `brand/offer.md`, `brand/voice.md`, `brand/pillars.md`, `brand/DESIGN.md`, `brand/proof.md` and `brand/funnel.md` exist and no answer says TO DO |
| 2 | Pieces | Each folder in `pipeline/scripts`, `pipeline/editing`, `pipeline/ready` and `library` has the name `YYYY-MM-DD_topic`, a `job.md`, and a Status that matches the folder it sits in |
| 3 | Ideas | Each row in `research/ideas.md` uses an exact pillar name, has a Stage (TOFU, MOFU or BOFU), its Status is an allowed word, and its Folder exists |
| 4 | Posted work | Each folder in `library/` has a row in `library/index.md`, and posts older than 7 days have numbers |
| 5 | Router | `CLAUDE.md` holds `@AGENTS.md`, and `AGENTS.md` is under 80 lines |
| 6 | Systems | Each system that says "works" also says how to run it. "Not built yet" is fine |
| 7 | Keys | No file holds what looks like a password, key or token. Search the text files, but never open a `.env` file |

`pipeline/TEMPLATE/` is a blank form. Skip it. Empty folders are fine in a new setup. So is an empty table: write "nothing to check yet", not "passes".
A TO DO in `brand/proof.md` or in the examples and mix of `brand/funnel.md` can wait. Scripts work without it. `brand/instagram-profile.md` is not part of check 1: a TO DO there is OK.

For check 7, run this from the `content` folder, with no changes (an edited version can need an extra approval). It prints file names only, never the key:

```bash
grep -rliE --exclude='.env*' --exclude='SKILL.md' -e '(password|secret|token|api.?key) *[:=] *[^ ]' -e '(^|[^a-z])(sk-|ghp_|xox[bp]-|akia)[a-z0-9]' .
```

No output means no key found. If the command did not run, the Result is "Not checked". Put that row first, and do not say the folder is OK.
Report the file name. Never show the key. Tell the owner to make a new key in that app's settings and delete the old one, because someone may already have a copy.

## Report

Show 1 table: Check, Result (OK, Fix or Nothing to check yet), and What to do, with the file name.
Put Fix rows first. Then give 1 next step: the 1 line the owner should say next. Examples: "Finish my setup", "Pick ideas". A gap in `brand/DESIGN.md`, `brand/proof.md` or "Not this" can wait, so do not make it the next step.
End with: "I changed nothing."
