# Laboratory startup
Version 0.1.0-lab is a connectivity bootstrap, not the V5 release.

Python 3.12 recommended. Install: `python -m pip install -r requirements.txt`. Start: `python main.py`.

Set these in the hosting environment, never in Git:
- DISCORD_TOKEN: separate Laboratory application's bot token.
- LAB_GUILD_ID: Laboratory Discord server ID.
- LAB_APPLICATION_ID: Laboratory application ID from Developer Portal.

Use only the Laboratory deployment. No OpenAI API key is needed. Do not reuse the production token, database or directory. Required bot access: view channels, send messages, embed links; previously approved attachment and history permissions may remain. No administrator or role/channel management permission.

Verify startup logs show two guild commands synced and connected. In the Laboratory run /ping and /council. Confirm neither command is registered globally by this code. Test failure with missing IDs and a mismatched application only in an isolated environment, not with production credentials.

No live deployment or integration test has been performed at publication. Roll back by stopping the Laboratory deployment and restoring a previously reviewed revision. The live production deployment is out of scope.
