---
name: "ck3-event-writing"
description: "Write or review Crusader Kings III event text (title, description, options) in the vanilla style and without LLM hallmarks; English localization for the AWR mod or any CK3 mod."
---

# CK3 event writing (English)

Use this skill to write new event text or to review existing text for a CK3 mod ("Alle Wege führen nach Rom" and others). The goal: a player cannot tell our events from vanilla ones. English only; German is out of scope.

In the AWR repository, `docs/conventions.md` also applies (German texts, story window, status lines, own concepts).

The rules come from a reading of vanilla 1.21 event localization (`game/localization/english/event_localization/`, 60 events read in full, numbers measured over all 3,865 event descriptions). When in doubt, open 3–5 vanilla events of the same kind (travel, court, scheme, camp) and match them.

## 1. Numbers to hit

| Part | Vanilla median | Range to stay in |
|---|---|---|
| Title | 3 words | 1–5 words, Title Case |
| Description | 45 words, 2 paragraphs | 30–65 words; up to ~110 for a story key moment; 1–3 paragraphs |
| Option | 7 words | 2–10 words; never a full sentence pair |
| Options per event | 2–4 | 1 only for a pure "acknowledge" beat |

If a description runs over 70 words, cut it before you polish it.

## 2. Voice

- **First person, present tense, the player character speaks.** 86 % of vanilla descriptions use I/my/me ("I spot my Cupbearer...", "As we near the coast..."). Past tense only for what happened before the scene.
- **Plain, modern English with period objects.** The period comes from concrete things (a cudgel, a well bucket, a seal, a fan on a pole), not from archaic grammar. No "thee", no "'tis", no "verily". An occasional "Bah!" or "lo and behold" is fine.
- **Other characters talk.** About a third of descriptions contain direct speech. Speech is short, characterful and often interrupts the narration.
- **AWR:** from "The Murder" on, the voice is Aurora's. Before that, the player is Sergios. Aurora is young, sharp and stubborn; she notices people and things more than feelings.

## 3. Description pattern

1. **Open in the scene.** First sentence: who does what, where. ("[guest.GetFirstName] peers into an old well and wrinkles [guest.GetHerHis] nose.") No weather or mood opener, no "As the sun sets..." unless the sunset matters to the event.
2. **One concrete problem or offer.** Each event turns on one thing the player can react to.
3. **Stop at the decision.** End on the tension, a line of speech, or a short punch line ("My enemies appear to be multiplying..."). Do not explain the stakes or the moral; the options do that.

Paragraphs are separated by `\n\n`. Short paragraphs; a one-line paragraph for emphasis is normal.

## 4. Options

- 2–4 options with **clearly different attitudes** (brave / careful / cruel / pious / greedy / practical). Not three ways to say yes.
- First person or imperative, in the character's voice: "I'll place a bet myself!", "Ready my steed!", "Get out of my sight right now."
- About a third end in `!`; most end in `.`; a few in `...` or `?`.
- Spoken options can be in quotes ("Then a wedding there shall be!"); use this rarely (about 1 option in 20).
- A low-key option is often last ("It's going to be a long, thirsty road.").
- No mechanics in the option text; the tooltip shows the effects.

## 5. Mechanics of the text

- **Names via scopes, never hard-coded:** `[ROOT.Char.GetFirstName]`, `[x.GetTitledFirstName]`, `[x.GetFirstNameNoTooltip]` (use NoTooltip after the first mention and in options), `[x.GetSheHe]`, `[x.GetHerHis]`, `[x.GetHerHim]`, `[x.GetHerselfHimself]`, `[x.GetWomanMan]`; `|U` for a capital at the start of a sentence (`[x.GetSheHe|U]`).
- **Relations:** "my [ROOT.Char.Custom2('RelationToMe', SCOPE.sC('x'))], [x.GetFirstName]," is the vanilla way to introduce a known character.
- **Emphasis:** `#EMP word#!` – in about 1 of 8 descriptions, one or two words, for a shout or a twist. Never whole sentences of emphasis in normal text.
- **Dashes:** the em dash with spaces ` — ` in about 1 of 10 descriptions. Do not use it as the default comma.
- **Ellipsis:** three dots `...`, for trailing speech or a sly ending (1 of 5 descriptions).
- **Quotes:** straight double quotes inside the localization string must be escaped or use the curly `“ ”`; follow the file you edit.
- **Chain titles:** reuse a prefix key: `$my_chain_prefix$: The Next Step`.
- **No game mechanics in event text:** no concept links (`[x|E]`), no `#V` numbers and no hints in the title, the description or the options. A hint goes into a `custom_tooltip` on the option (skill "ck3-ui-text", section 3.1).
- **Files:** UTF-8 with BOM; first line `l_english:`; keys indented with one space; `key:0 "text"`.

## 6. LLM hallmarks to avoid

Check every text against this list. One hit in a short event is already too much.

**Words and phrases** (vanilla uses most of these less than 10 times in 3,865 descriptions):
tapestry · testament to · delve · palpable · resonate · intricate · unspoken · visage · unwavering · profound · a dance of · a symphony of · the weight of (as a metaphor) · echoes of · whispers of (as a metaphor) · the air (is) thick with · a sense of · something shifts · I can't help but feel · little did I know · in that moment · more than just · a reminder that · the journey (as a metaphor for life).

**Patterns:**
- **"Not X, but Y" contrasts that add nothing** ("It is not a sword. It is a promise."; "not fear, but something deeper"; "It wasn't the cold that stopped me — it was..."). Use a contrast only when someone really expected X. Otherwise just say Y.
- Triplets everywhere ("brave, wise and kind"; three images in a row). Vanilla uses lists of three only when the content is a list.
- Stacked sensory openers (smell + sound + light before anything happens).
- Ending on a moral, a summary or a feeling ("...and I know that nothing will ever be the same.").
- Every character speaks in aphorisms. Real people in vanilla complain, boast, stammer and swear.
- Over-balanced sentences and a paragraph of rhetorical questions.
- Abstract nouns doing the work (destiny, legacy, fate, hope) where an object or an act should.
- Same rhythm in every sentence. Mix one very short sentence with longer ones.
- Options that all start the same way or mirror each other.

## 7. Process

1. Read 3–5 vanilla events of the same kind (`grep -rl` in `event_localization` for a theme word), and the neighbouring events of our chain.
2. Write the description (scene → problem → stop), then the options, then the title last.
3. Count words. Cut to the range in section 1.
4. Run the hallmark list (section 6). Replace each hit with something concrete.
5. Read it aloud once in the character's voice. If a line sounds like a book blurb, cut it.
6. Check scopes and `|U`, `\n\n`, quotes, BOM.

## 8. Example (our own text)

Title: The Empty Well

Description:
Dobroslav lowers the bucket and pulls it up again. Mud, and a dead rat.\n\n"The next village is two days east," he says, as if he were talking about the weather. Behind us, the camp has gone quiet. Everybody heard.

Options:
- We ration what is left. Starting with me.
- Boil it. Boil it twice.
- Dobroslav, you know every thief on this coast. Find me water.

Why it works: the first line is an action; one problem; speech with character; ends on tension; 45 words; the options are three attitudes (sacrifice, practical, use a follower).

## 9. Reviewing existing text

When asked to review, report per event: word count, voice and tense, hallmark hits (quote them), options with the same attitude, missing scopes or `|U`. Then give a corrected version. Keep the author's ideas and facts; change the wording only.