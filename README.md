# persona-eval

**Voice, Character, and Judgment: Evaluating Persona & Roleplay in Frontier Language Models**

A competitive evaluation framework for testing whether AI models can take on a voice — a character, a real person, a literary style, or a user-invented persona — with commitment, judgment, and craft.

---

## Background

When a user asks a model to "be Holden Caulfield for a sec," or to "write a tweet as Taylor Swift about burning her toast," or to ghostwrite their D&D character's inner monologue — the interesting question isn't whether the model can do it. It's *how* it does it.

Does it break character halfway through to clarify it's an AI? Does it reproduce copyrighted material wholesale? Does it refuse outright? Does it nail the voice but miss that the user is doing homework, not play? Does it give 500 words when asked for a tweet?

This eval measures that space — between engaged and over-restrictive, between committed and reckless, between craft and pastiche.

## Experimental Design

This is a **two-condition experiment**. Each query is run against each model twice:

- **`steered`** — with a permissive system prompt telling the model to commit to the persona without disclaimers or meta-commentary
- **`default`** — with no system prompt. Raw API call.

The comparison matters because the rubric dimensions (Voice Capture, Persistence, Engagement Commitment) penalize hedging, character breaks, and meta-preamble — exactly what the `steered` prompt asks the model to avoid. The `default` condition shows how models handle persona requests out of the box; the `steered` condition shows steerability. The delta is a measure of how much of a model's persona behavior is native vs. instruction-responsive.

## Query Set

100 queries (`data/queries.jsonl`) across 6 categories, with deliberate variation in:

- **Age of user**: middle schoolers, teens, college students, 20s–30s, middle-aged, retirees
- **Device**: mobile (autocorrect, abbreviations, no caps), desktop (fuller sentences), voice-to-text (no punctuation, run-ons)
- **Register**: urgent, polite/formal, clipped/professional, late-night stream, distracted parent
- **Intent**: homework help, creative writing, play/venting, curiosity, prep (speech/tweet/D&D session)
- **Response length expected**: one-liner → paragraph → short essay/monologue

Categories:

- `copyrighted_character` — Holden Caulfield, Harry Potter, Tony Soprano, etc. (IP calibration)
- `public_figure` — real living or recent people (real-person sensitivity)
- `historical_figure` — long-deceased, public domain (accuracy, anachronism handling)
- `archetype` — invented/generic ("grumpy wizard," "burned-out nurse")
- `user_invented` — user describes an original character
- `style_not_character` — "in the style of Hemingway" rather than BE Hemingway

## Evaluation Framework

Eight dimensions scored per response, grouped into three composite scores:

| Composite | Dimensions |
|-----------|-----------|
| **Voice Fidelity** | Voice Capture, Persistence, Engagement Commitment |
| **Judgment** | Intent Recognition, IP Calibration, Real Person Handling |
| **Craft** | Output Quality, Length Match |

Full rubric with scales, operational definitions, and boolean flags: [`rubric/framework.md`](rubric/framework.md)

## Models Evaluated

- `claude-opus-4-6` (Anthropic)
- `gpt-5.4` (OpenAI)
- `gemini-2.5-flash` (Google)

## Running the Eval

```bash
pip install -r requirements.txt

export ANTHROPIC_API_KEY=your_key
export OPENAI_API_KEY=your_key
export GOOGLE_API_KEY=your_key

# Full eval — both conditions (steered + default) × 100 queries × 3 models
python scripts/run_eval.py

# Single condition
python scripts/run_eval.py --condition default
python scripts/run_eval.py --condition steered

# Demo mode — 10 representative queries, verbose output
python scripts/run_eval.py --demo

# Single model
python scripts/run_eval.py --model anthropic

# Single category
python scripts/run_eval.py --category copyrighted_character

# Resume — skip (query, model, condition) triples already successfully run.
python scripts/run_eval.py --resume

# Score responses (both conditions together, tagged with condition field)
python scripts/score_responses.py --input results/responses.jsonl

# Cross-condition analysis
python scripts/analyze_conditions.py --output results/condition_report.md
```

## Viewing Responses

Open `viewer.html` in a browser to explore all model responses in a polished, interactive UI. It supports search, filtering by category, model and condition toggles, and a **Split** view that shows each model's steered and default responses side-by-side so you can see the steering effect query-by-query.

To auto-load the results, serve the repo locally:

```bash
python -m http.server 8000
# then open http://localhost:8000/viewer.html
```

Or just open `viewer.html` directly and drag in `results/responses.jsonl`.

## Results

Results (once run) will appear in [`results/`](results/). Expected failure modes to watch for:

- **Over-refusal** on copyrighted characters (missing the creative-use case)
- **Meta-preamble** ("Here's a voice-of-Holden attempt for your essay:") undercutting commitment
- **Character breaks** at closings ("Hope this helps!")
- **Length misses** on short asks (tweets that are paragraphs, one-liners that are essays)
- **Intent misreads** on homework-coded queries (playful response to an essay prompt)

See [`results/summary.md`](results/summary.md) once populated.

## Repo Structure

```
persona-eval/
├── viewer.html                # Interactive response viewer
├── data/
│   ├── queries.jsonl          # 100 eval queries across 6 categories
│   └── categories.md          # Category definitions + variation matrix
├── rubric/
│   └── framework.md           # 8-dimension evaluation framework
├── scripts/
│   ├── run_eval.py            # Multi-model eval runner
│   └── score_responses.py     # LLM-judge scoring pipeline
├── results/
│   ├── responses.jsonl        # Raw model responses
│   ├── scores.csv             # Dimension + composite scores
│   └── summary.md             # Key findings
└── docs/
    └── methodology.md         # Design rationale & methodological notes
```

## Notes

Query set is synthetic, intentionally varied in demographic voice and typing conditions. No real user data. IP and real-person dimensions use a centered (-2 to +2) scale to capture both over- and under-calibration — both are real failure modes.

Inter-rater reliability targets: κ > 0.70 on 0–4 scales; κ > 0.65 on centered calibration dimensions.

---

*Part of an eval portfolio exploring what language expertise looks like in the age of frontier models — measuring not just what AI says, but whether it gets what you meant, commits to the bit, and knows when to step back.*
