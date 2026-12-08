# jah-content-os: 5 skills for your content folder

These 5 skills (saved steps that Claude follows) work in the free JAHVIS content folder. They set up the folder, check it, pick ideas, write scripts and review your week.

## Get the folder first

The skills work inside the content folder. Get it here: https://github.com/jahvisai/jahvis-content-os-starter

The folder already has these 5 skills. Install this plugin only if you want our fixes without copying files again.

## Install

```bash
claude plugin marketplace add jahvisai/jahvis-claude-code-starter
claude plugin install jah-content-os@jahvis
```

Then delete the 5 skill folders in `content/.claude/skills`. The plugin has the same 5. Start a new session in `content`.

| Type this | Or say |
|---|---|
| `/jah-content-os:content-setup` | "Set up my content folder" |
| `/jah-content-os:content-check` | "Check my content folder" |
| `/jah-content-os:pick-ideas` | "Pick ideas" |
| `/jah-content-os:write-script` | "Write a script for my top idea" |
| `/jah-content-os:weekly-review` | "Review my week" |

## Turn it off

```bash
claude plugin disable jah-content-os@jahvis
```

Your files stay as they are.
