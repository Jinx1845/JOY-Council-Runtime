# Laboratory preview 0.2.0
Development branch only. No production deployment.

Implemented: private /council menu, six technical synthetic practice scenarios (rally capacity, rein assignments, point differential, relocation reserves, conditional buffs, upgrade costs), choice-specific debriefs, next/replay/home navigation, owner/guild component restriction, clear status display. No AI requests, no persistent player records or XP, no real game data. All quantities and mechanics assumptions are labeled training fixtures; leadership must validate real game mechanics before scored publication.

Review requirements: confirm practice content with leadership before making it scored. This does not fulfill the full Gambit academy or Council Chambers acceptance criteria. V5 recovery/audit remains outstanding.

Test commands:
- python -m unittest -v test_gambit
- python -m compileall -q main.py chambers.py gambit.py test_gambit.py

Live Laboratory acceptance after code review: verify both slash commands, each practice option, back/next/replay, second user's inability to control first user's session, expiration and restart. Verify the host uses the reviewed Git revision and correct Laboratory credentials. Check host-local changes against Git before updating; never overwrite production.

Rollback: stop only Laboratory deployment, restore reviewed previous runtime revision and start again. No database migrations or environment variable changes needed for this preview. Do not enable automatic deployment of unreviewed commits.
