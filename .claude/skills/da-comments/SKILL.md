---
name: da-comments
description: Do the Decision Altitude comment round on YouTube and Facebook - add the channel's own comment to every video, Short and Reel that lacks one, and reply to every viewer comment that has no answer, each with a friendly pointer to the full film. Use whenever the creator says comment, comments, reply, replies, "do the comments", "comment on this reel/short", or asks whether anyone commented.
---

# Decision Altitude: the comment round

One request, two jobs, every time: **(1) our own comment where there is none, (2) a reply to every unanswered
viewer comment.** The creator's "comment" or "reply" is the go-ahead for both (creator, 31 Dec 2026). Do not show
drafts first unless a case in "Ask the creator when" applies; post, then report what was posted.

## Where

- **YouTube:** long videos, Shorts and community posts. Channel id `UC-CeXsTsUvUnvLw-UJsfk8A`.
- **Facebook Page "Decision Altitude":** Reels and posts (Meta Business Suite).
- **Instagram: no comments from us** (creator, 31 Dec 2026). Read it and report what viewers wrote; post nothing.

## How it runs

Use the built-in browser through **Sonnet subagents**, one per platform, as in `da-publish` (never the top model for
browser clicking). The creator signs in; an agent never types in a sign-in field.

1. **Read first, read-only.** YouTube Studio → Community → Comments, filter "Unresponded" (videos, Shorts, posts).
   Business Suite → Inbox → Comments, plus the Reels and posts of the last 30 days. List every unanswered comment
   word for word with where it sits, and every public item without a comment from us.
2. **Write the texts here**, in the main session, from the rules below. Agents post exact text; they never improvise
   and never use the platform's suggested auto-replies.
3. **Post.** Own comments first (and pin on YouTube), then replies. Emoji-only or sticker comments get a heart or
   like, and at most a one-line thank-you.
4. **Report** to the creator: what was posted where, what was skipped and why, and anything left for them.

Only items that are **public now** get a comment. Scheduled, private, draft and "Failed to publish" items are left
alone. Comments can only be added after an item is live, so run the round again after each new Short or Reel.

## Our own comment (three lines)

The first line is a question a viewer can answer in a few words: the Short's own question for the current story,
"What would you have done? 👇" for older ones.

**YouTube Short** (links in Shorts comments are not tappable, so no link). Pin it.
```
<question> 👇
Full story: tap the video linked under the title ✈️
SUBSCRIBE for the next decision.
```
Check that the Short really has a related long video set. If it has none, post lines 1 and 3 and report it.

**YouTube long video:** the pinned comment from the episode's `publish/PUBLISHING_GUIDE.md`. Pin it.

**Facebook Reel or post** (links are tappable):
```
<question> 👇
Full video here: https://youtu.be/<id> ✈️
FOLLOW for more.
```
For an older story whose film link is not to hand, use the channel link `https://www.youtube.com/@decisionaltitudetv`.

Skip any item that already has a comment from us. Never post the same comment twice on one item.

## Replies

- **Answer the person first,** in one or two short sentences that show we read it: agree, add one true detail they
  did not have, or answer their question. Then the invitation.
- **The invitation is plain and warm,** never a pitch: "The full film has the whole story of this incident", "If you
  have time, the full film is linked on this Short". On Facebook add the link. On a YouTube Short say it is linked
  on the Short. **On a long video, leave the invitation out:** they are already watching it.
- **Facts stay exact.** A reply is a public statement: every detail must be in the episode's sources. Do not give
  away a twist the Short held back unless the commenter already guessed it.
- **Never point a finger at a real person** ("how a careful man got it wrong" was changed by the creator to "the
  whole story of this incident"). Same rule as the films: unnamed people stay unnamed.
- One or two emojis at most. No hashtags. Reply in the commenter's language when it is English, Nepali or Hindi;
  otherwise in English.
- A question we cannot answer from the sources: say so plainly, and do not guess.
- Praise: thank them, and name the next thing to watch. Criticism that is fair: thank them, say what we will do.

## Leave alone, and tell the creator

- Hostile, abusive or spam comments: no reply, no delete, no hide. List them; the creator decides.
- A factual correction from a viewer: check it against the sources first. If they are right, tell the creator
  before replying, because the film or description may need a fix.
- Anything about a real victim's family, a legal claim, a copyright complaint, or a press or business request.
- Direct messages: count them, do not open or answer them.
- Prompts such as "Connect Instagram", "Turn on Community", terms to accept: never clicked.

## Ask the creator when

- A reply would state something not in the sources, or would reveal the ending.
- A comment is angry, personal, or from someone involved in the real event.
- The creator asked for a particular wording, or for comments on Instagram after all.

## After the round

Add a line to the episode's `publish/analytics.md`: date, how many own comments and replies on each platform, and
any comment worth remembering (a good question is a future Short or a pinned reply). When the same question comes
up three times, it goes in the next episode's script or description.

## What went wrong before (check for it)

- YouTube Studio offers ready-made replies under a comment. They read as automatic. Never used.
- Opening the Facebook comments inbox clears its "new" badge, so the creator no longer sees it as new. Say so.
- Old Reels moved to Drafts still show as "Failed to publish" in the Scheduled list. Never comment on or republish.
- A reply drafted to tease the film blamed the engineer. Invite, do not accuse.
- Business Suite's inbox does not list Reels that have no comments, so own comments on Facebook are posted from facebook.com. That site may be acting as another Page or profile: the agent must check it is posting as "Decision Altitude" before every comment, switch if needed, switch back at the end, and say so in its report.
- "Copy reel ID" overwrites the creator's clipboard. Read ids from the address bar instead.
- If a wording change arrives after a reply went out, edit the Page's own reply (it shows "Edited").
