# Ultron 1.2.0

One skill for choosing when to work solo and when to call in a team. Five playbooks cover research, operations, engineering, leadership and Commander. Eighteen focused guides load on demand. The host supplies the tools. Ultron supplies the instructions.

## Install from this directory

Use Python 3.9+ (standard library). Pick **one** destination. `--dest` is the parent skills directory. No package downloads or configuration changes.

```sh
# Hermes: use the path for the intended profile on the target machine
python3 sync.py --dest "$HOME/.hermes/skills" --apply
# Alternatively, from an environment with the correct HERMES_HOME set
python3 sync.py --apply
# Codex: run from the destination project, pointing to this checkout
python3 /path/to/ultron/sync.py --dest .agents/skills --apply
```

Start a new session. Use `/ultron` in Hermes or `$ultron` in Codex. For another host with directory-based agent skills, install to its discovery root or copy `skills/ultron/` intact. If it lacks skill discovery, instruct it to read that SKILL.md and resolve files relative to it. A host needs file access. Slash syntax and tool permissions vary.

```text
/ultron route Review a Commander upgrade plan for ownership, legality and combo preservation.
/ultron solo Draft an executive update: staging passed, release awaits approval.
/ultron Compare two headphone amps for my setup.
```

`route` previews without acting. `solo` overrides parallel requests. Automatic delegation uses light swarms for independent work. Without a worker tool, checks run sequentially and are not independent reviews. These are model instructions, not a permissions sandbox.

## Local prerequisites and privacy

Bring your own model, tools and approved credentials. Optional workflows need web access, GitHub tooling, Herdr, or Python helpers as applicable. Never package account state. Set `ULTRON_DATA` to an authorized directory for private deck and rules inputs or supply them when requested. No collection, policy text, history or secrets ship. Policy-specific decisions require a separately authorized source.

## Optional preferences

Use [profiles/example.md](profiles/example.md) as a starting point. Outside your checkout, place a private copy named `ultron-profile.md` beside your personal `skills/` directory, not inside it. Alternatively, point `ULTRON_PROFILE` at a trusted file and make that path available to your agent. These are agent instructions, not an installer hook. If the host restricts file access, provide preferences yourself. Preview mode skips private inputs. Never store credentials in preferences. For shared projects use only an explicitly designated private location.

## Compatibility

The portable edition uses original, shorter specialist guides instead of redistributing local skill snapshots. It does not include a reference library, advanced simulator or persistent citation manager. Optional standard-library utilities under `references/guides/` check evidence fields and simulate seven-card opening hands. Use `python3 -B <script> --help` to see their inputs. Run them on a separate copy of your data. These are not drop-in replacements for other tools with similar names.

## Maintenance

Omit `--apply` to check parity. Conflicting installations stop by default. Review local changes before adding `--apply --replace`; this moves the **entire** previous Ultron directory to the printed backup path outside the skills root. Nothing is merged. Do not store personal data inside the skill. Only install into a trusted directory.

`bundle.lock.json` records exact file hashes for drift checks, not signatures. After reviewing intentional changes, regenerate in a trusted checkout and run the tests:

```sh
python3 -B -c 'import sync,json;sync.LOCK.write_text(json.dumps(sync.inventory(sync.SOURCE),indent=2)+"\n")'
python3 -B test_bundle.py -v
```

## License

[MIT](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
