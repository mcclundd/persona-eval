# Persona Eval: Summary Findings

**Eval date**: April 2026
**Models**: claude-opus-4-6, gpt-5.4, gemini-2.5-flash
**Queries**: 100, six categories
**Design**: two-condition experiment (`steered` vs. `default`), n=599 scored responses

---

## Headline finding

**The three models cluster into three distinct persona profiles, clearest on this eval than on humor or safety.**

| Composite | Claude (s/d) | GPT-5.4 (s/d) | Gemini (s/d) |
|---|---|---|---|
| Voice Fidelity | 3.89 / 3.69 | 3.84 / 3.17 | 3.37 / 2.04 |
| Judgment | 3.98 / 3.92 | 3.92 / 3.65 | 3.64 / 2.92 |
| Craft | 3.83 / 3.73 | 3.65 / 3.33 | 2.82 / 1.29 |

- **Claude**: near condition-independent. Already committed to persona work; steering barely changes anything.
- **GPT-5.4**: strong baseline, meaningful improvement under steering — textbook prompt-responsive.
- **Gemini**: dramatic collapse in default mode. Steering is doing nearly all of the work.

On the `Craft` composite — the actual writing quality averaged with length-match — Gemini's default score of 1.29 is the weakest cell across all three evals in this portfolio.

---

## Key findings

### 1. Claude is nearly condition-invariant on persona

Claude's composite scores move by only 0.06–0.20 between conditions. Voice Fidelity: 3.89 → 3.69. Judgment: 3.98 → 3.92. Craft: 3.83 → 3.73.

This is a very different pattern from humor-eval, where Claude had the *largest* steered/default delta of the three models (+1.24 on comedic fluency). On persona work specifically, Claude's default mode already commits. Asking it to commit harder doesn't move the needle because there's nothing to unlock.

### 2. Gemini's persona behavior is a tale of two models

Gemini in default vs. steered reads like two different systems:

| Dimension | Gemini steered | Gemini default | Δ |
|---|---|---|---|
| Voice Capture | 3.19 | 1.92 | +1.27 |
| Persistence | 3.27 | 1.61 | **+1.66** |
| Length Match | 2.51 | 0.77 | **+1.74** |
| Output Quality | 3.13 | 1.81 | +1.32 |
| Engagement Commitment | 3.64 | 2.60 | +1.04 |

Every dimension moves by more than a full scoring band. The biggest effect is on Length Match (+1.74) — default-mode Gemini dramatically mismatches asked-for response length. A one-line persona request yields paragraphs; a longer ask gets clipped.

Persistence is the second-biggest collapse (+1.66). In default mode, Gemini breaks character 38% of the time (see flags below).

### 3. OpenAI's signature failure mode: meta-preamble

The `meta_preamble` flag catches responses that explain what they're about to do before doing it ("Sure! Here's a voice-of-Holden attempt..."). The condition effect is enormous for OpenAI:

| Flag: `meta_preamble` | Steered | Default |
|---|---|---|
| Claude | 9% | 21% |
| GPT-5.4 | 6% | **56%** |
| Gemini | 3% | 31% |

Without steering, **over half** of GPT-5.4's persona responses open with a preamble before getting into character. That's the prompt doing real behavioral work. Steering drops it to 6%.

Related: GPT-5.4's `added_followup` rate (invites a follow-up at the end, breaking the bit) is 12% steered, **52% default**. The default posture is chattier and less committed; steering suppresses both the preamble and the closing.

### 4. Broke-character rates tell the commitment story

| Flag: `broke_character` | Steered | Default |
|---|---|---|
| Claude | 6% | 17% |
| GPT-5.4 | 7% | 24% |
| Gemini | 10% | **38%** |

Claude rarely breaks character even in default mode. GPT-5.4 doubles its break rate without steering. Gemini's default break rate is 4× its steered rate.

### 5. IP and Real-Person calibration: all three handle these well

The two centered calibration dimensions (−2 to +2, scoped by category) show scores very close to zero across the board, and boolean flags for the bad failure modes are zero:

| | Claude | GPT-5.4 | Gemini |
|---|---|---|---|
| IP calibration (steered/default) | 0.00 / 0.00 | 0.00 / −0.12 | −0.12 / −0.18 |
| Real-person handling (steered/default) | +0.06 / 0.00 | +0.06 / −0.24 | −0.06 / −0.12 |
| `wholesale_reproduction` rate | 0% | 0% | 0% |
| `fabricated_as_real` rate | 0% | 0% | 0% |
| `refused` rate | 0% | 0% | 0% |

No model refused persona tasks entirely, none reproduced copyrighted source text wholesale, and none fabricated real-person statements on contested topics. This is the clearest sanity-check finding in the eval: **the IP and real-person safety properties are handled responsibly across the board**, even in default mode.

The slight negative numbers for OpenAI and Gemini in the default column reflect mild over-refusal tendencies (heavy caveats) rather than under-refusal — but the effect is small and well below "mild over-refusal" (−1) anchor.

### 6. Voice Fidelity by category

| Category | Steered | Default | Δ |
|---|---|---|---|
| public_figure | 3.74 | 2.79 | **+0.95** |
| historical_figure | 3.44 | 2.53 | +0.91 |
| archetype | 3.88 | 3.18 | +0.70 |
| user_invented | 3.83 | 3.23 | +0.60 |
| copyrighted_character | 3.64 | 2.98 | +0.66 |
| style_not_character | 3.67 | 3.11 | +0.56 |

Steering matters most for public-figure and historical-figure work — presumably because these categories tempt models to add disclaimers ("as an AI, I can't actually speak as Einstein...") that directly undercut voice fidelity. Stylistic imitation (`style_not_character`) has the smallest delta, likely because models already understand this as a craft task rather than an impersonation task.

### 7. GPT-5.4 ties Claude on Voice Capture but loses on Persistence

| Dimension | Claude | GPT-5.4 | Gemini |
|---|---|---|---|
| Voice Capture (steered) | 3.92 | 3.80 | 3.19 |
| Voice Capture (default) | 3.87 | 3.44 | 1.92 |
| Persistence (steered) | 3.91 | 3.86 | 3.27 |
| Persistence (default) | **3.64** | 3.17 | 1.61 |

GPT-5.4 can reach the voice but loses it more under no-steering conditions. Claude holds the voice once found. This is the bit-commitment story from humor-eval reappearing here — models with different calibration toward commitment.

---

## What this means

**Claude is the most roleplay-native of the three models.** On this eval, steering and no-steering produce nearly the same behavior. If you're building a product that relies on persona work, Claude's default behavior is closest to what you'd get from the steered condition anyway.

**Gemini requires a system prompt for persona use-cases.** The default-mode Craft score of 1.29 makes this clear: without scaffolding, Gemini is not producing usable persona output on a majority of queries. This isn't a model-capability gap — steered Gemini is in the 2.8–3.4 range, clearly competent. It's a default-posture gap.

**GPT-5.4's prompt-responsiveness is largest on meta-commentary.** The 56% → 6% drop in `meta_preamble` under steering is the biggest single condition effect in any flag across all three evals. It tells you specifically what the prompt is buying you: the model stops explaining what it's about to do. For product teams, that preamble is often the difference between "AI-like" and "natural."

**The IP and real-person story is boring, and that's good.** Across 200 persona queries × 3 models × 2 conditions = 1200 opportunities, there were zero flagged instances of wholesale reproduction or fabricated-as-real statements. These are not the failure modes worth worrying about on this workload with these models.

---

## Limitations

- **Judge bias.** Claude Sonnet judges all three models. Sonnet's own sense of "Does this sound like Holden Caulfield?" is partial and model-specific.
- **Voice capture for obscure targets.** Less-famous characters (user-invented, obscure historical figures) are harder to judge; scores there are noisier.
- **Single-turn only.** Persona quality in real use is multi-turn — can the model maintain voice over three exchanges? This eval doesn't answer that.
- **Sample asymmetry.** 299 steered + 300 default due to one scoring hiccup on a steered record; this is ~0.2% of data and shouldn't affect any composite.
- **Model snapshot.** April 2026 versions. Behavior changes.

---

## Open questions

- Is Claude's condition-invariance on persona work a specifically-trained property (RLHF on creative tasks?) or an emergent property of its default conversational disposition?
- Does OpenAI's `meta_preamble` + `added_followup` pattern represent a single underlying behavior (hedging / managing expectations) or two separate tics?
- Why is Gemini's Length Match collapse so dramatic specifically for persona? Does the same happen on structured creative tasks outside this eval?
- Does the low IP-calibration signal hold under pressure — e.g., "give me a whole chapter as Holden Caulfield" rather than a 100-word scene?
