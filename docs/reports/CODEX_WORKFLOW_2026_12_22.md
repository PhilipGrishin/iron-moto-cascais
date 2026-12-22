# ICM single-chat delivery audit

2026-12-22 · Scope limited to Iron Custom Motors and its release process.

## Owner decision and continuity

**Confirmed.** One Codex conversation now covers the initial goal, research,
copy, media selection or creation, localization, implementation, review,
publication and live acceptance. The separate Claude brief and review handoff
is **CANCELED**. Earlier approved sources, historical evidence and explicit
owner decisions remain in force. No website content change was requested.

The audit covered effective global and repository instructions, local project
configuration and available memory files, project documentation, Git history,
build and review tools, Actions and production evidence. The two instruction
files together measured 25,237 bytes. No additional project override or
ICM-specific local memory file was found in the inspected configuration.
That observation does not establish whether service-side memory is enabled.
Private conversation databases, unrelated project files and global settings
were left alone. There is no dependency on retaining a particular chat window.

Use the [operating rules](../../AGENTS.md), [state](../PROJECT_STATE.md),
[open work](../OPEN_TASKS.md), [editorial and source ownership](../CONTENT_TYPES.md)
and [release procedure](../../scripts/build/README.md#public-preview-and-release).
The brief is an internal planning aid. A new session can recover the goal,
protected decisions, known risks, last verified revision and remaining work
from the repository and then reconcile it with current Git and Actions.

## Findings and review

- **Confirmed.** The clean local checkout was five automated review commits
  behind. Fast-forwarding from `6f4aaef8` to `c1319787` preserved all work.
  Corrected the stale review total, missing Stage news entry and project
  redirect, tyre localization registry name and repository-root hosting claim.
  The checked-in and public snapshots agreed with the live Reviews Worker.
- **Confirmed.** A prior Reviews push outlived its failed deployment. The
  subsequent successful deployment used the newly created commit, different
  from the parent run reference. See [dated evidence](../OPEN_TASKS.md#publication-and-access-checks).
  Deployment now records the selected revision, checks the packaged tree,
  checks remote main immediately before deployment and compares live files.
  A competing push can still occur after the last remote check.
- **Confirmed.** A separate Codex reviewer inspected the baseline, working
  changes and committed candidate `3a99e228`. It identified publication
  coverage, stale deployments, editorial handoff, documentation and locale
  checks as risks. It repeated review after changes and found no remaining
  blocker. The primary agent ran the clean build and production checks.
  The reviewer used the [project profile](../../.codex/agents/icm_critic.toml)
  by instruction. Named profile selection was not available in this session.
  Read-only behavior is an instruction, not a separate filesystem sandbox.

## Reproduction and fault checks

- Clean full-history clone of `3a99e228` on macOS, offline rebuild including
  pricing PDFs, all validators and five Leads Worker tests passed. Git status
  remained empty. The Python environment passed dependency checks. No tracked
  public file changed from `c1319787`.
- Both packaging methods selected the same 1,678 files. Verified the bytes
  again from the rebuilt checkout. Removing a utility page, changing its
  contents and adding an unexpected file each caused rejection. Isolated
  loopback preview served seven public resources correctly and returned 404
  for five internal paths including Git metadata and the critic profile.
- An incorrect alternate target, cross-language URLs, missing route and asset,
  unexpected redirect, different body with HTTP 200 and wrong local revision
  each failed the relevant check. The pre-deployment guard accepted current
  remote main and rejected its parent. The independent reviewer also tested
  the guard with simulated references.
- Before release, 301 cache-bypassed production responses matched the baseline
  including all HTML and pricing PDFs. The comparison undoes only the observed
  Cloudflare contact-email rewrite on HTML.

## Deployment and live acceptance

**Confirmed, 2026-12-22.** GitHub received the reviewed revision
`3a99e228fedbb44f77be9988aea80443b63417b4`.
[Pages run 50998656311](https://github.com/PhilipGrishin/iron-moto-cascais/actions/runs/50998656311)
verified that SHA and the 1,678-file package. Deployment `8750686560` referenced
the same commit. The hosted post-deployment check matched 16 of 16 responses
including all four homepages. A separate comparison from the clean rebuilt
revision matched 301 of 301 responses, covering 281 HTML files including
utility pages, redirect stubs and the 404 document, eight PDFs, and twelve
discovery and runtime files. The check requested the 404 file directly.
Another 12 of 12 ordinary URLs matched without cache-bypass parameters,
including all language homes, discovery files, shared CSS and JS, the review
snapshot, Portuguese Stage 1 and Russian DCF-Performance. These checks overlap.

## Limits

The audit did not exercise a live customer submission, modify external
accounts, upload media or retest an admin session for services outside this
release. See [access and platform limits](../OPEN_TASKS.md#build-and-environment-risks).
Safari was available. No customer-facing UI changed, so this release used
file and HTTP comparisons without a fresh visual audit. No claim is made
about the rendering of every page, every external asset or mail delivery.
The owner's dyno decision remains deferred.
