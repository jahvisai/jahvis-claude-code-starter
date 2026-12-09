---
name: content-setup
description: Set up the content folder by interview. Asks at most 7 questions, 1 at a time, and saves each answer to a brand file before the next question. Use for "set up my content folder", "start the setup", "finish my setup", or when brand files still say TO DO and the owner wants to start.
---

# Set up the content folder

The owner may be new to Claude. Use plain words. Ask 1 question, then wait.
Keep the answers in the files, so a closed window loses nothing.

If this folder has no `brand/` and no `pipeline/`, stop. Say: "Open your `content` folder in Claude, then ask again."

## Before question 1

1. Read `AGENTS.md`, `my-rules.md` and the files in `brand/`.
2. If there is a `context/` folder here or 1 folder up, read it. It may hold answers. If there is none, or you cannot look, say nothing about it.
3. Say: "I have up to 7 questions. It takes about 15 minutes. I save each answer, so you can stop at any time. Say skip if you do not know."

Skip a question when its file has a real answer and no TO DO. If `context/` holds the answer, show it in 1 line and ask: "Keep this, or change it?"

## The 7 questions

| # | Ask | Save in |
|---|---|---|
| 1 | What is your business called, and what do you do, in 1 or 2 sentences? | the Business line in `AGENTS.md` |
| 2 | Who is your best customer? What problem do they want fixed, and how do they say it? | `brand/audience.md` |
| 3 | What do you sell? For each one: the name, the price, who it is for and how people buy it. | `brand/offer.md` |
| 4 | Paste 2 or 3 posts, emails or messages you wrote yourself. Are there words you never say? | `brand/voice.md` |
| 5 | Which 3 topics do you want to post about again and again? | `brand/pillars.md` |
| 6 | Which colors and fonts do you use, and which 3 words say how your brand feels? | `brand/DESIGN.md` |
| 7 | Where do you post and how often, and what must I never do or say? | `my-rules.md` |

How to ask:

- Questions 1 to 4, 6 and 7 are facts. Do not suggest an answer.
- Question 4 needs real text. If they describe their voice, ask 1 more time for a paste. If they have none, leave TO DO.
- Question 5: suggest 3 topics from answers 1 to 3. Next to each, show the offer it leads to and a share of posts: 40%, 30%, 30%. Say: "Keep these, or tell me yours." Save only after they answer. If they name their own topics, use the same shares in their order and tell them.
- Ask no other questions. If 1 part of an answer is missing, leave TO DO there.
- Never ask for a password, key or login.

## After each answer, before the next question

1. Save it in the file. Keep the headings. Replace only the TO DO it answers.
2. Open the file and check that the answer is there. If the save failed, fix it first.
3. Say in 1 short line what you saved and where. Then ask the next question.

How to save:

- **Use the owner's words.** Add no price, result, customer or story they did not give you.
- **Skipped or missing parts stay TO DO.**
- **Voice:** save the samples word for word. Then write rules you can see in them, each with a short quote. Write 1 or 2 rules from 1 short sample, and at most 8. A clear rule is "most sentences are under 12 words". "Friendly" is too vague. Fill "Words I say a lot" from the samples. Fill "Words I never say" only from what the owner tells you.
- **Pillars:** keep the names the owner chose. Write What from what they said. Leave Not this as TO DO if they did not say it. For Revenue lane, use an offer from `brand/offer.md`.
- **The 1 thing I ask people to do,** in `my-rules.md`: use how people buy, from question 3, and tell the owner what you wrote.
- **Private details:** do not save a customer's name, phone or address unless the owner says yes.

Leave `brand/proof.md` and `brand/instagram-profile.md` alone, and do not ask about them. The owner fills them later.

## At the end

1. List what you saved, in plain words with the file name. Then list what is still TO DO.
2. Say what is missing before a first script. A script needs audience, offer and pillars. Without voice samples it will sound less like them.
3. Say: "Next, say: Pick ideas."

Write only in `AGENTS.md` (the Business line), `brand/` and `my-rules.md`.
