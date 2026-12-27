# OMNICOMMANDER IDRAE CORE (zip import)

Imported from a zip archive. A collection of Python scripts for remote command orchestration: a Discord bot and webhook listener that forward prompts to a local Ollama LLM, Discord status updates, Docker-based self-deployment helpers, a "final/armored" self-deploy build with XOR obfuscation and daily key rotation, and a swarm-runner script. GitHub push automation targets `jasonclarkagain/OMNICOMMANDER-IDRAE-CORE`.

## What's inside

- `omni.py` — core `OmniCommander` class: async shell helpers, Discord status posts (webhook URL and GitHub remote left blank to configure)
- `omni_bot.py` — Discord bot (discord.py) relaying messages to Ollama
- `omni_webhook.py` — Discord webhook listener running commands against the project dir
- `omni_final.py` — "V5" self-deploy build with XOR obfuscation and a date-derived daily master key
- `omni_deploy_self.py`, `launch_omni.sh` — Docker/permissions setup and self-push-to-GitHub helpers
- `omni_delegate.py`, `omni_unfiltered.py`, `omni_test.py`, `omni_tool.py`, `generated_tool.py`, `swarm_run.py` — delegation, test, and swarm orchestration scripts
- `zipFile.zip` — the original imported archive (contains an earlier copy of the same scripts)

## Status

Unverified code drop — scripts reference a specific local project dir (`~/omnicommander_project`), blank webhook/bot credentials, and a local Ollama endpoint; not runnable as-is without configuration.
