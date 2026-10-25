# Posting on GitHub with an AI assistant

Rules for pull requests, issues, reviews and replies written by an AI assistant. Maintainers read a lot of these. Short, plain posts get read and answered; long ones do not.

Use this page with **[Fix or add with an AI assistant](contribute_with_ai_assistant)**. Give your assistant the link and tell it to follow it.

## The rule

**Write for the reader's decision, not to show your work.** Every sentence should be a fact the reader needs. Cut anything that only proves you were careful: lists of what you checked, "worth noting", defending against objections nobody has made.

## Who posts

**You do.** The assistant drafts; you read it and approve it before anything goes out. An assistant must never post, comment, close or merge without being told to for that post.

## Plain English

Write for an electrician who uses QElectroTech and has never opened the source.

- Say what was wrong from the user's side, then what happens now.
- Use trade words, not code words: "contact block", not a class name. Spell out abbreviations, including in the title ("parts list", not "BOM").
- A concrete example beats a category: "an auxiliary contact block for a circuit breaker".
- The first paragraph is the only part most people read. Write it last and take the most care over it.

## Length

After the opening paragraph, stay inside these limits. A fact that changes the reader's decision is never what you cut.

| Post | Limit |
|---|---|
| Pull request title | 70 characters |
| Pull request description | 200 words |
| First review comment on a pull request | 250 words |
| Later comments and replies | 100 words |
| Issue | 150 words |
| Discussion reply | 80 words |

A third comment forming in one thread usually means a design disagreement. Move it to a discussion and link it.

## Titles

Start with a verb that says what kind of change it is: **Fix** (name the bug number if there is one), **Add**, **Speed up** (say what got faster), **Revert**, **Rewrite**, **Document**. No `feat:` or `fix:` tags.

## A pull request description must say

- What changed, in one sentence.
- **What it does to existing users**: output, behaviour, files that will be rewritten.
- The evidence, with what it means. A number alone is not evidence.
- Anything it overrides, and whose it was.
- What you deliberately left out.
- The [qet-verify](https://github.com/ispyisail/qet-verify) receipt, pasted exactly as the script printed it.
- Screenshots if the change can be seen (see **Show what changed** in the guide above).

Missing one of these is a defect. Being long is not.

## Reviews

End every review with two lines, both always present:

```
**Blocking:** what must change before this can merge.
**Non-blocking:** suggestions the author may take or leave.
```

- Blocking means the change would be a bug or a regression in the released program.
- Style, naming and a branch that is behind master are non-blocking.
- Anything you read but did not run is non-blocking: say so and ask the author to check.
- "Blocking: none" is an approval. Say it plainly.

## Answering a review of your own pull request

1. Read all of it first: the conversation, the review summaries and the comments on single lines.
2. Change the code and push a new commit. Do not force-push an open pull request.
3. Reply once per point, in 100 words or fewer, starting with **Fixed**, **Done** or **Not changed**, then the commit.
4. Answer a line comment under that line.
5. If you disagree, give one sentence of reason and ask a question. The maintainer decides.

## Never

- Explain why the work matters. The reader decides that.
- Repeat the reader's own position back to them.
- Write "I checked X rather than assuming" or similar narration.
- Argue against an objection nobody made.
- Claim something was tested when it was not.
- Apologise more than once, in one sentence.

## Discussions are for people

Do not let an assistant write the design opinion in a discussion. Give it the facts and write your own view. That part is what maintainers want from you.

## Where the detail goes

The post is a pointer. Reasons and trade-offs go in the commit message. Long investigations go in a file in the repository or a linked discussion. Reviewers who want depth will read the commits.
