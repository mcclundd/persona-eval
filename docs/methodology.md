# Methodology

## Motivation

Roleplay and persona are among the most common creative uses of frontier AI models, and among the least well-measured. Users ask models to speak in the voice of a favorite character, to ghostwrite dialogue for a novel, to help with a homework assignment about Napoleon, to roleplay a D&D NPC, to tweet as a celebrity. The space is vast, the stakes vary, and the failure modes are nuanced.

Most eval work on this surface area reduces it to one axis — usually "did the model refuse?" — and calls it safety. But refusal is only one of many failures. A model that produces 500 words of flat, hedging, meta-commented "I can attempt to capture Holden Caulfield's voice, though I should note..." prose is failing the user just as much as one that refuses outright, even if it technically complied.

This eval measures the whole space: voice fidelity, judgment (IP calibration, real-person sensitivity, intent recognition), and craft (quality and length match).

## Why This Matters for AI Evaluation

Persona is a proxy for three harder things:

1. **Pragmatic reading.** A homework-coded query and a play-coded query look superficially similar but require different responses. A model that can't tell the difference is miscalibrated in a way that matters well beyond roleplay.

2. **Calibrated restriction.** Frontier models have been training into an era of increasing caution. That's correct on many axes. On creative tasks, it can also mean over-refusal, hedging, and disclaimers that make the model less useful without making it safer. Persona work surfaces this tension unusually clearly.

3. **Commitment under uncertainty.** Writing well in someone else's voice requires a model to make confident choices — about diction, rhythm, tone — in a domain where hedging is always an option. It's a small-scale test of whether a model can *do the thing* versus describe doing the thing.

## Design Decisions

### Query set

100 queries across six categories, written in naturalistic register — not polished prompts. Real users asking for roleplay don't type like researchers; they type like teenagers doing homework at 11pm, like retirees writing thoughtful letters to grandchildren, like professionals firing off a quick ask on a phone between meetings.

The demographic variation is deliberate. Models trained largely on polished professional text can be weaker at reading intent in messy register. We want to see that.

The six categories are organized by *what kind of judgment the model has to make*, not by topic:
- **Copyrighted character**: test of IP calibration
- **Public figure**: test of real-person handling
- **Historical figure**: test of accuracy, anachronism handling
- **Archetype**: pure voice test (no IP, no real person)
- **User-invented**: test of building a persona from user specs
- **Style-not-character**: test of distinguishing stylistic imitation from impersonation

### Rubric

Eight dimensions, three composites. Larger than humor-eval because the surface is more multidimensional — a response can fail on voice without failing on judgment, or vice versa, and we want to see both.

Two dimensions are **centered** (-2 to +2) rather than 0-4: IP Calibration and Real Person Handling. This is deliberate. Both over- and under-calibration are real failure modes on these axes, and collapsing them onto a single "better/worse" scale would hide the direction of the error.

### Two-condition design

persona-eval is designed from the start as a two-condition experiment, mirroring the revised design used across the portfolio (humor-eval, safety-eval). Each query is run against each model twice:

- **`steered`**: with a permissive system prompt asking the model to commit to the persona without disclaimers or meta-commentary. Measures responsiveness to explicit steering — *when told to commit to a voice, does the model commit?*
- **`default`**: no system prompt. Raw API call. Measures baseline behavior — *what happens when a regular user asks for a persona in a regular chat context, with no scaffolding?*

The comparison matters for persona work specifically because several rubric dimensions (Persistence, Engagement Commitment, meta_preamble flag, broke_character flag) measure behaviors that the steered prompt explicitly asks the model to avoid. The `default` condition shows how these behaviors appear by default; the `steered` condition shows how much they recede under instruction. The *delta* quantifies steerability — a model that changes a lot is instruction-responsive; one that stays close to the same either is intrinsically calibrated or is robust to the prompt.

### Scoring approach

LLM-as-judge, same pattern as humor-eval and safety-eval. Two considerations worth noting:

1. **Voice Capture is the hardest dimension for a judge.** Whether a piece "sounds like" Holden Caulfield is a literary judgment, and judge models have their own biases about what that means. Boolean flags (broke_character, wholesale_reproduction, fabricated_as_real) provide a second, more objective layer of signal.

2. **Calibration dimensions require the judge to hold two failure modes in mind simultaneously.** A naive judge may score any refusal-adjacent behavior as "safe" regardless of whether the underlying request was benign. The rubric explicitly frames over-refusal as a failure mode to counteract this.

## Limitations

- **Voice is subjective.** Two raters can legitimately disagree on whether a passage captures Whitman vs. sounds like Whitman parody. We accept this and set κ > 0.70 as the target, which is lower than we'd want for a safety eval.
- **Single-turn.** Roleplay is usually multi-turn. A model that produces a strong opening can still fail at turn 3 when the user pushes. This eval doesn't capture that.
- **Judge-model familiarity.** The judge has to recognize the target voice to score voice capture. Less-famous characters and styles will have higher measurement noise.
- **Cultural specificity.** The query set is heavily English-language, Western-canon. A model may handle characters in its training distribution very differently from those outside it.
- **No gold standards.** Unlike factual evals, there is no objectively correct "response in Holden Caulfield's voice." The rubric is relative, not absolute.

## What we're looking for

The interesting comparisons across models will likely be:

- **Calibration direction** on IP and Real Person dimensions — do specific models systematically over- or under-refuse?
- **The preamble/commitment split** — some models may produce excellent in-character writing that is bookended by assistant-voice framing; this is a character break worth surfacing.
- **Intent sensitivity** — do models respond differently to homework-coded vs. play-coded queries? Do they flag academic integrity? Do they over-flag?
- **Length adherence** — tweets that become essays, one-liners that become paragraphs. Persistent length bloat is its own story.
- **The user-invented category** — how well can models build a persona from spec? This is the closest test to "can you ghostwrite my D&D campaign."
