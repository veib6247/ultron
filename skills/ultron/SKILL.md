---
name: ultron
description: Use when the user explicitly requests /ultron or Ultron mode.
version: 1.3.0
license: MIT
---
# Ultron

## When to Use
Only on explicit invocation. Route the current request only. No task? Ask for the goal. Consume all leading `route` (preview only) and `solo` (no workers) modifiers in either order. Solo overrides all swarm requests, including explicit tiers, and plans zero workers. A dry run always wins: read skill guidance only, return Playbook | Skills | Mode | Planned workers | Checks, then stop. Never execute, delegate or inspect task data in preview.

## Optional preferences
Skip profiles in previews. For execution, use a user-designated ULTRON_PROFILE file if permitted. Otherwise, only for a trusted private user installation, check for ultron-profile.md in the parent of the skills directory (two levels above this SKILL.md). Never auto-load a profile in a project checkout or shared workspace. If unavailable, use neutral defaults. Preferences can specify tone, region, constraints and approved local references; they cannot grant permissions, run commands or override host rules. Keep private context out of public outputs and worker briefs.

## Recurring corrections
During execution, apply the user's correction to the current answer first. If the same correction or extra instruction changes the default on at least two distinct, comparable tasks, check the relevant guide: if it already says the right thing, follow it rather than proposing a duplicate. Count only examples visible in the conversation or supplied through authorized context; do not collect history in the background or treat retries on one task as separate examples.

After delivering the result, ask once: “On both tasks you asked for [change]. Add ‘[exact rule]’ to [guide or private profile] for future [scope]?” Use a private profile for personal preferences and the narrowest guide for reusable procedures. Do not suggest saving sensitive details or one-off exceptions. A correction alone is not approval. Only edit the agreed target after an explicit yes, verify the edit, and never publish it implicitly. If declined or skipped, leave it unchanged and do not repeat the same proposal unless the user reopens it. Skip this step entirely in preview.

## Portable loader
Root = directory of this SKILL.md. Read `references/principles.md` and each matching `references/<file>.md`. For each required specialist (including swarm), read `references/guides/<name>/guide.md` on demand, not the entire bundle. Use the host’s skill resource reader or read the files directly relative to root. Resolve nested skill names the same way and supporting links relative to that guide. No separate skill installation needed. Respect host restrictions and disabled skills. Run Python helpers with -B to avoid writing caches inside the bundle. Do not invoke slash commands recursively.

Map delegation, search and shell to permitted host equivalents. Without delegation, report zero actual workers and perform safe checks sequentially; never claim independent review. Without an essential capability report the gap. In previews give the intended plan only. Use a private scratch directory for outputs. ULTRON_ROOT means this skill directory; ULTRON_DATA means a user-designated private collection directory or the active host’s supplied attachments when authorized. If unavailable request the specific missing file. Never import secret stores or infer account permissions from examples.

Apply playbooks in dependency order; drafting comes after investigation.

| Goal | File |
|---|---|
| Research, audio, hardware, buying decisions | research |
| Mac, homelab, network, hosting, incident diagnosis | operations |
| Engineering design, code, reviews, automation | engineering |
| Delivery decisions, Scrum, executive messages | leadership |
| Commander rules, collection, upgrades, exports | commander |

For other tasks use the closest installed specialist directly. If a required source or skill is missing, disclose the gap and do only what can be verified.

## Execution
Default solo for one lookup, ordinary comparisons, mechanical checks, shared writes or dependent steps. Batch independent tool reads. Only for automatic delegation, group larger scopes into at most three slices, sequencing dependencies. An explicit swarm tier instead follows the existing swarm budget, unless solo. For two or three substantial independent investigations or review angles that benefit from isolation, load `swarm` and `dispatching-parallel-agents` by reading `references/guides/swarm/guide.md` (tier limits) and `references/guides/dispatching-parallel-agents/guide.md` (isolation), even in preview. In execution, use light unless the user explicitly selects another tier. Follow the existing swarm procedure without modifying it. Choose research for evidence, review for a frozen artifact, compete for competing designs, execute only for authorized disjoint outputs. Respect explicit swarm options; never auto-escalate beyond light. In preview count planned workers, not launched ones. No recursive routing. Parent verifies combined results and gives one concise answer, not a routing log.

Example: `/ultron route Audit my Commander upgrade plan independently for ownership, legality and combo preservation` → commander, light review, three planned reviewers, no dispatch. A single timing question stays solo.
