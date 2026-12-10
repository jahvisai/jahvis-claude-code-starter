---
name: weekly-review
description: Review the week's posts from the owner's real numbers, compare them with their own older posts, and suggest at most 3 lessons. Writes to research/learnings.md only after a yes. Use for "review my week", "weekly review", "what worked", or when the owner pastes post numbers.
---

# Review the week's posts

If this folder has no `brand/` and no `pipeline/`, stop. Say: "Open your `content` folder in Claude, then ask again."

## 1. Get the numbers

1. Read `library/index.md`, `brand/pillars.md`, `brand/funnel.md`, `research/ideas.md` and `research/learnings.md`. A post's stage is in its row on `research/ideas.md`. Match by Folder.
2. If there are no rows, stop. Say: "You have no posts here yet. After you post, say: I posted it, here is the link."
3. List the posts from the last 7 days, plus older posts with no numbers. Ask the owner to paste their numbers or a screenshot: views, likes, comments, saves and shares. Tell them where to look: open the post in the app and tap its insights.
4. Save the numbers in `library/index.md` with today's date under Checked. Leave a number empty if you do not have it. Never guess one.

## 2. Compare

- Compare a post only with the owner's own posts on the same app, like Instagram with Instagram.
- Compare posts of about the same age. A post from yesterday has had less time.
- Find the middle value of their older posts. Say how far above or below it each post is.
- Look at saves, shares and comments next to views. Many views and no saves is a different result from few views and many saves.
- Read `script.md` of the best and the weakest post. Compare the opening line, topic, pillar and ask.
- Count posts per pillar and compare with the targets in `brand/pillars.md`.
- Group the posts by stage (TOFU, MOFU, BOFU). Count them and compare with the mix in `brand/funnel.md`. A post with no stage is "untagged": list it, and do not guess its stage.
- Judge each stage by its own number, not by views: TOFU by watch time and shares, MOFU by saves, follows and keyword messages, BOFU by clicks, bookings and sales. Ask the owner for the numbers you lack, like keyword messages and bookings.

With fewer than 5 posts on 1 app, say: "This is too few to be sure." Call each lesson a guess to test.

## 3. Show the review

1. A table: post, pillar, stage, views, saves, and above or below your middle.
2. What seems to have worked, and what did not, with the numbers. Say "may" when you cannot know why.
3. At most 3 lessons. For each: what we learned, the posts and numbers behind it, and what to do next week. No good evidence means no lesson. Say so.

## Suggest a mix change

Do this only when there are at least 4 weeks of posts. Use the 4-week rule in `brand/funnel.md`:

- Compare each stage with the owner's own last 4 weeks.
- Name which of the 4 cases fits, with the numbers.
- Suggest 1 change of at most 10 points between 2 stages. Say it is a test.
- Fewer than 4 weeks: say "Too early to change the mix. Keep it for now." and stop.
- Do not edit `brand/funnel.md` unless the owner says yes.

## 4. Ask, then save

Ask: "Which lessons do I save? Say 1, 2, 3 or none." Wait.

- Only a clear yes to a lesson lets you write it. No answer, or "looks good" about the review, is not a yes. Ask again.
- Add 1 row per approved lesson to `research/learnings.md`. Never change or remove an old row without a yes.
- If a new lesson goes against an old one, show both and ask which to keep.
- Do not change `brand/` or `my-rules.md` here.

End with: "Next, say: Pick ideas."
