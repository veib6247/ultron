# Install Ultron

Ultron is one directory-based skill. Its entry point is `skills/ultron/SKILL.md`. Keep the entire `skills/ultron/` tree together. The installer uses Python 3.9+ and the standard library. No package installation, credentials or background service required.

## 1. Choose the destination

Identify the host running this conversation, not just which commands exist on the machine. Use **one** destination. `DEST` is the directory that contains skills, not the `ultron` directory itself. These examples use a POSIX shell.

**Hermes:** Confirm the active profile with the host. For a named profile, `hermes -p NAME config path` shows its configuration path. Use the `skills` directory next to that file. If `HERMES_HOME` is already confirmed to point to that profile:

```sh
DEST="${HERMES_HOME:?Confirm the active profile first}/skills"
```

For the default profile at its standard location only, use `DEST="$HOME/.hermes/skills"`.

**Codex, project scope:** Run this in the project where you want Ultron available, before cloning the installer elsewhere:

```sh
DEST="$PWD/.agents/skills"
```

**Other hosts:** Check the host's documentation for a supported skill directory and scope. Set `DEST` to its absolute path. If the host cannot persist skills but can read files, ask it to read `skills/ultron/SKILL.md` from a trusted checkout and follow its relative links for this session. That is not a permanent install.

## 2. Get the source and install

If you already have a reviewed checkout, run the installer from its root. Otherwise, in the same shell as step 1:

```sh
SOURCE="$(mktemp -d)" && git clone --depth 1 https://github.com/veib6247/ultron.git "$SOURCE/ultron" && cd "$SOURCE/ultron"
```

Check that the clone succeeded. Review `sync.py` and the skill instructions before running code. The lock checks file consistency, not the identity of the publisher.

```sh
python3 sync.py --dest "${DEST:?Choose a destination first}" --apply
python3 sync.py --dest "$DEST"
```

The second command checks without writing. An identical installation is safe to repeat. If a check fails, investigate the message before continuing. Without Python, copy `skills/ultron/` intact to a new `ultron/` under the chosen skills directory and compare the two trees. Do not merge into an existing folder. Python helpers still require Python.

## 3. Verify discovery

Start a fresh session in the same profile or project. In Hermes, check `hermes skills list --enabled-only` (add `-p NAME` after `hermes` for a named profile). Try one of these previews:

```text
/ultron route Draft a short release update.
```

```text
$ultron route Draft a short release update.
```

Use the first in Hermes and the second in Codex. Expect a leadership plan with no workers launched, not a drafted update. If the files match but the skill is missing, verify the active profile, scope and host discovery settings. Don't install duplicate copies to guess the right path.

## Update or roll back

Get a fresh checkout, review the new revision and set `DEST` to the original skills directory. Run the check without `--apply`. If the installed copy differs, inspect any local changes. Only after approval to replace it:

```sh
python3 sync.py --dest "${DEST:?Choose the original destination}" --apply --replace
python3 sync.py --dest "$DEST"
```

Save the printed backup path. Replacement moves the previous directory outside the skills root; it does not merge changes. To roll back, move the new installation aside first, restore the saved `ultron` directory to its original location and repeat the discovery check.

## Uninstall

Confirm the exact destination and inspect `$DEST/ultron/SKILL.md` for `name: ultron`. Move only that `ultron` directory to a safe location outside skill discovery. Keep private preferences and other skills intact. Start a fresh session and confirm Ultron is no longer listed. Delete the moved copy only when you no longer need it.
