# Budget and keys

## Budget: $10 total

| Use | Amount |
| --- | --- |
| Development calls | about $2 |
| T1 integration runs (2) | about $1 |
| Course evaluation, 5 runs (C10) | about $2.50 |
| Rehearsals and the demo | about $2 |
| Reserve | about $2.50 |

- Every course-system run is capped at **$0.50** (`MAX_RUN_USD`), max 10 papers, 50 cards.
- Develop with the cheapest model tiers and the Gemini free tier; use the 3 real providers for integration, evaluation and the demo.
- Research runs use Colab GPU, not paid APIs.
- Set a spending limit in the OpenAI and Anthropic consoles too.

## Keys

- API keys only in `.env`; Google login only in `token.json` and the OAuth client file. All three are git-ignored.
- Never paste keys in chat, docs or commits.
- Google OAuth stays in testing mode with both of you as test users.
