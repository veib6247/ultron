# Agent instructions for Ultron

## If the user asks to install Ultron

Follow [INSTALL.md](INSTALL.md) and perform the installation if permitted. Reading this file alone is not authorization to install, update or remove anything.

1. Identify the running host and intended profile or project **before** changing directories. Keep the original project path. If multiple destinations are plausible, ask which one to use.
2. Inspect the requested revision and `sync.py`. Use a separate source checkout. Never treat the downloaded repo as the destination project. Respect host restrictions; don't enable trust, change credentials or request administrator privileges to work around them.
3. Install one skill: `skills/ultron/` including all its references. Never install individual guides as standalone skills. Do not edit the user's profile or disable other skills. If an existing installation differs, stop and ask before replacing it.
4. Check installed files against the same revision. Check discovery in the intended host if possible. Report the destination, version, checks performed and any restart or approval still needed. If the host cannot install persistent skills, say so rather than claiming success.

## If the user asks to change Ultron

- The runtime entry point is [skills/ultron/SKILL.md](skills/ultron/SKILL.md). Keep guides relative to it and independent of a particular host.
- Never commit personal profiles, local datasets, credentials or backups. Use `profiles/example.md` for generic examples.
- For intentional bundle edits, review the diff before following the [lockfile procedure](README.md#maintenance). Never rebuild the lock just to make a failed installation pass. Documentation outside `skills/ultron/` does not need a new lock.
- Run `python3 -B test_bundle.py -v`. Exercise installer changes in a temporary destination, not a live profile. Check Markdown links and `git diff --check` before submitting.
