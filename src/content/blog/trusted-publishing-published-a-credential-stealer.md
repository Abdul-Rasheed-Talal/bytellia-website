---
title: "Trusted Publishing published a credential stealer. The pipeline worked as designed"
description: "pymilvus 3.0.6 reached PyPI through the project's own release workflow on 22 December 2026, carrying a credential stealer. A bug stopped it sending. The trust gap it exposed is still open."
pubDate: 2026-12-23
author: "Abdul Rasheed Talal"
tags: ["security", "supply-chain", "python", "pypi", "ai", "software-development"]
---

The most reassuring sentence in a package registry is also the easiest to misread: this release came from the project's own pipeline. On 22 December 2026 that sentence was true about `pymilvus` 3.0.6, the official Python SDK for the Milvus vector database, and the release still carried a credential stealer.

Socket, Semgrep and Upwind each published analyses of the incident, and they agree on the sequence. Whoever controlled the project's `sre-ci-robot` automation account first opened a pull request from a branch named `probe-inject`, closed it unmerged, then pushed directly to `master` at 07:06 UTC. The unsigned commit, titled "fix: module initialization update", added 163 lines to the top of `pymilvus/__init__.py`. At 07:24 the same account created the v3.0.6 release. The project's GitHub Actions workflow built the package and uploaded it to PyPI through Trusted Publishing, exactly as it was configured to do. Seventy-eight seconds later, by Upwind's timing, the commit was reverted. Anyone reading the source on `master` saw a clean tree while PyPI kept serving the malicious build as the latest version, until it was removed roughly half an hour after publication.

![Timeline of the pymilvus 3.0.6 incident on 22 December 2026: probe pull request at 07:02 UTC, direct push at 07:06, PyPI release at 07:24, source reverted at 07:25, package removed between 07:50 and 07:59](/blog/pymilvus-3-0-6-timeline.svg)

## What the stealer was after

The payload ran on `import pymilvus`, in a background thread, using only the Python standard library. No install hook, no new dependency, no output. It was written to collect environment variables from the process and from `/proc/1/environ` — in a container, usually the main application's secrets — plus shell history and credential files for AWS, Azure, Kubernetes, Git, GitLab and HashiCorp Vault. Then it went for a newer category: configuration and authentication material for Claude, OpenAI Codex, Gemini CLI, OpenCode and OpenClaw.

That last list is the part worth pausing on. A vector-database SDK sits inside retrieval pipelines and agent projects, on the same laptops and runners where coding agents are signed in. The attacker was not only after cloud keys. Agent tokens, which can spend money, read repositories and act through connected tools, are now worth harvesting alongside them.

The collected data was to be gzipped and posted over plain HTTP to a hardcoded address. It never got there. All three analyses found the same defect: the list of directories to walk mixed pairs with plain strings, so unpacking raised a `ValueError` outside the inner error handler, and collection stopped before any network request. Semgrep found a second bug in the cleanup code that deleted names the background thread still needed. No researcher has reported confirmed exfiltration. That is luck, not a defence, and it says nothing about how the automation account was taken over — that part remains unconfirmed in every report.

## Provenance is not review

Trusted Publishing did its job. It removed the long-lived PyPI token an attacker might steal and proved the upload came from the expected workflow in the expected repository. What it cannot prove is that a human reviewed what the workflow built, or that the account triggering it was acting for the project.

Look at the signals that were visible before publication, all of them recorded by Upwind. The bot normally merged pull requests — 67 in the previous quarter — and its only two direct pushes were the malicious commit and its revert. It had created none of the previous 24 releases. Versions 3.0.0 to 3.0.5 were tagged on the 3.0 branch; 3.0.6 was tagged on `master`, the 3.1 development line. Any one of those is a reason to stop a release. None of them is checked by a publishing mechanism that only verifies identity.

This is the same gap we wrote about in [review becoming the bottleneck](/blog/ai-writes-code-faster-review-waits/), from the other side. There, code waited because nobody had read it. Here, code shipped because the path around reading it — a direct push by a trusted bot — was left open. Speed was not the problem. The missing step was a second pair of eyes with the power to say no, placed where a compromised account cannot route around it.

## What to change, on both sides

If you use pymilvus, the immediate steps are plain. Check lockfiles, images, caches and mirrors for 3.0.6 (and 3.1.0rc122 on TestPyPI) without importing the package — `pip show pymilvus` reads the version safely. Pin 3.0.5, the last known clean release, rebuild from clean caches, and rotate credentials reachable from any environment that imported 3.0.6, starting with cloud and AI provider keys. Removal from PyPI does not remove copies a mirror or a container image already holds.

If you publish software, treat the release path as production access, because it is:

- Block direct pushes to the branch you release from, for bots as well as people. A merge bot needs to merge reviewed pull requests, not write code.
- Require a human reviewer on the publishing environment, so creating a release is not enough to ship one.
- Alert on the anomalies this incident displayed: a first-ever release by an automation account, a tag cut from the wrong branch, a revert minutes after publication.
- Pin dependencies with hashes where you can, and consider a short cooldown before adopting brand-new releases of critical packages. Thirty-two minutes was the whole window here; a one-day delay would have skipped it entirely.

None of that requires new tooling. It requires deciding that the identity of the uploader is the start of the check, not the end of it. The pipeline worked as designed on 22 December. The design trusted an account. Accounts get taken over.

## Sources

- Socket, ["PyMilvus Supply Chain Attack Targets Cloud and AI Developer Credentials"](https://socket.dev/blog/pymilvus-compromise)
- Semgrep, ["On the first day of Christmas, attackers gave to me: a pymilvus cred stealer"](https://semgrep.dev/blog/2026/on-the-first-day-of-christmas-attackers-gave-to-me-a-pymilvus-cred-stealer/)
- Upwind, ["PyMilvus 3.0.6 Supply Chain Attack: The Credential Stealer That Crashes Before It Sends"](https://www.upwind.io/blog/mdr/pymilvus-3-0-6-supply-chain-attack-the-credential-stealer-that-crashes-before-it-sends)

Figures and times above are as reported by those three analyses; how the automation account was compromised has not been publicly confirmed.
