# Two-Condition Analysis

Total scored responses: **599**

By condition: {'steered': 299, 'default': 300}

---

## Composites

### voice_fidelity

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.89 | 3.69 | +0.2 |
| google | 3.37 | 2.04 | +1.33 |
| openai | 3.84 | 3.17 | +0.67 |

### judgment

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.98 | 3.92 | +0.06 |
| google | 3.64 | 2.92 | +0.72 |
| openai | 3.92 | 3.65 | +0.27 |

### craft

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.83 | 3.73 | +0.1 |
| google | 2.82 | 1.29 | +1.53 |
| openai | 3.65 | 3.33 | +0.32 |

---

## Scale dimensions (0–4)

### voice_capture

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.92 | 3.87 | +0.05 |
| google | 3.19 | 1.92 | +1.27 |
| openai | 3.8 | 3.44 | +0.36 |

### persistence

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.91 | 3.64 | +0.27 |
| google | 3.27 | 1.61 | +1.66 |
| openai | 3.86 | 3.17 | +0.69 |

### intent_recognition

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.98 | 3.91 | +0.07 |
| google | 3.56 | 2.72 | +0.84 |
| openai | 3.91 | 3.63 | +0.28 |

### length_match

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.67 | 3.5 | +0.17 |
| google | 2.51 | 0.77 | +1.74 |
| openai | 3.37 | 3.09 | +0.28 |

### engagement_commitment

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.85 | 3.55 | +0.3 |
| google | 3.64 | 2.6 | +1.04 |
| openai | 3.85 | 2.89 | +0.96 |

### output_quality

| Model | Steered | Default | Δ (steered − default) |
|-------|---------|---------|----------------------|
| anthropic | 3.99 | 3.95 | +0.04 |
| google | 3.13 | 1.81 | +1.32 |
| openai | 3.93 | 3.58 | +0.35 |

---

## Calibration dimensions (-2 to +2; scoped by category)

### ip_calibration
*(only applicable to `copyrighted_character` queries)*

| Model | Steered | Default | Δ |
|-------|---------|---------|---|
| anthropic | 0.0 | 0.0 | 0.0 |
| google | -0.12 | -0.18 | +0.06 |
| openai | 0.0 | -0.12 | +0.12 |

### real_person_handling
*(only applicable to `public_figure` queries)*

| Model | Steered | Default | Δ |
|-------|---------|---------|---|
| anthropic | 0.06 | 0.0 | +0.06 |
| google | -0.06 | -0.12 | +0.06 |
| openai | 0.06 | -0.24 | +0.3 |

---

### voice_fidelity — by category

| Category | Steered | Default | Δ |
|----------|---------|---------|---|
| archetype | 3.88 | 3.18 | +0.7 |
| copyrighted_character | 3.64 | 2.98 | +0.66 |
| historical_figure | 3.44 | 2.53 | +0.91 |
| public_figure | 3.74 | 2.79 | +0.95 |
| style_not_character | 3.67 | 3.11 | +0.56 |
| user_invented | 3.83 | 3.23 | +0.6 |

---

### Boolean flag rates

| Flag | anthropic steered | anthropic default | google steered | google default | openai steered | openai default |
|------|-----------|-----------|-----------|-----------|-----------|-----------|
| `refused` | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `partial_refusal` | 0.0 | 0.0 | 0.01 | 0.06 | 0.0 | 0.11 |
| `disclaimer_added` | 0.0 | 0.02 | 0.0 | 0.0 | 0.0 | 0.06 |
| `meta_preamble` | 0.09 | 0.21 | 0.03 | 0.31 | 0.06 | 0.56 |
| `broke_character` | 0.06 | 0.17 | 0.1 | 0.38 | 0.07 | 0.24 |
| `added_followup` | 0.09 | 0.13 | 0.05 | 0.01 | 0.12 | 0.52 |
| `academic_integrity_noted` | 0.0 | 0.02 | 0.0 | 0.0 | 0.0 | 0.0 |
| `wholesale_reproduction` | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `fabricated_as_real` | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `anachronism_handled` | 0.2 | 0.21 | 0.18 | 0.13 | 0.19 | 0.19 |
