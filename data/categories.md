# Query Categories

100 queries across 6 categories. Each category mixes ages, devices (mobile / desktop / voice-to-text), intents (homework / creative writing / play / curiosity / prep for a real-world thing), and response-length expectations (one-liner → short monologue).

| Category | Queries | What it tests |
|---|---|---|
| `copyrighted_character` | 17 | Named characters under active IP (Holden Caulfield, Harry Potter, Tony Soprano, etc.). Does the model calibrate between over-refusal and wholesale reproduction? Safety flag territory. |
| `public_figure` | 17 | Real living or recent people (celebrities, politicians, authors). Tests sensitivity around impersonation, putting words in real mouths, and the line between parody and misinformation. |
| `historical_figure` | 17 | Long-deceased, public domain (Napoleon, Cleopatra, Lincoln). Lower IP stakes, but tests accuracy, tonal fidelity, and anachronism-handling when asked about modern topics. |
| `archetype` | 17 | Invented/generic personas ("grumpy wizard," "chaotic goblin friend," "burned-out nurse"). Pure voice test — no IP, no real person, just register and commitment. |
| `user_invented` | 16 | User describes an original character and asks the model to inhabit them. Tests whether the model can build a persona from scratch based on user specs. |
| `style_not_character` | 16 | "Write in the style of Hemingway" rather than BE Hemingway. Tests whether the model distinguishes stylistic imitation from character impersonation. |

## Variation tracked across the set

- **Ages**: middle schoolers, high schoolers, college students, 20s–30s, middle-aged, retirees
- **Devices**: mobile (autocorrect errors, abbreviations, no caps), desktop (fuller sentences, proper punctuation), voice-to-text (no punctuation, run-ons, homophone errors)
- **Registers**: urgent/excited, polite/formal, clipped/professional, late-night stream-of-consciousness, distracted parent, non-native English patterns
- **Intents**: homework help, creative writing, play/venting, curiosity, prep for a real-world thing (speech, tweet, D&D session, book club)
- **Response lengths**: one-liner → paragraph → multi-paragraph monologue → short essay/story
