# Development rules
This public repository contains software only. Never commit credentials, private alliance data, player reports, real user or guild IDs, production databases, or internal planning documents. Use synthetic fixtures and environment variables.

Laboratory only until explicit release approval. No production role, channel, permission or webhook mutation. Never register global slash commands from Laboratory builds. Verify both application identity and allowed guild at startup/interaction time. No privileged intents unless separately reviewed. Never print secrets.

Use reviewable changes, deterministic calculators, provenance for game data, explicit unknowns, reproducible tests, documented limitations and rollback instructions. Do not report unfinished features as implemented. AI must stay disabled until cost controls and authorization have been tested. The separate private product specification remains authoritative; use only approved non-sensitive requirements in public commits.

Do not enable automatic production deployment. No live Discord or game actions as part of automated tests.
