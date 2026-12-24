---
title: "A fake credential now tests whether AI providers delete your prompts"
description: "OpenRouter's four provider tiers take effect today, 24 December 2026, backed by canary probes on 1,436 endpoints. The traps can catch a provider reading stored prompts. They cannot prove deletion, and that gap is the interesting part."
pubDate: 2026-12-24
author: "Abdul Rasheed Talal"
tags: ["ai", "privacy", "security", "inference", "software-development"]
---

Zero data retention has always been a promise you could not check. A provider says it deletes your prompt after answering. You send source code, a customer record, an unreleased plan. The response comes back, and from your side of the API there is no difference between a provider that deleted everything and one that wrote your prompt to a log file it will keep for a year.

OpenRouter, which routes requests across many model providers, has spent December building ways to check. Its four provider tiers take effect today, 24 December 2026. The mechanism underneath is simple: put something in the prompt that should never be touched, then watch whether anyone touches it.

## The trap

OpenRouter says it now sends scheduled canary probes to every endpoint it routes to: 1,436 endpoints across 88 providers, including all 1,162 on its public zero-data-retention list. Each probe is pinned to one endpoint and carries freshly minted, single-use traps inside otherwise ordinary traffic — a zero-privilege credential, a unique link.

The logic is simple. If the prompt is deleted, the trap stays quiet forever. If someone later reads the stored prompt and tries the credential, follows the link, or even resolves the unique hostname over DNS, that action is logged, and because each trap was minted for one probe, the hit points back to the exact endpoint that received it. The traps stay live after the request ends, so a prompt pulled from a log, cache or backup days later can still give itself away.

Timing is what separates a violation from normal behaviour. An inference stack may legitimately fetch a URL while serving a request, for an attachment or a built-in web tool. Once the response has finished, nothing should still be acting on the prompt. Activity after that point implies the prompt was kept and then used.

The probes also run on endpoints without zero data retention. Keeping prompts for abuse monitoring may be allowed; acting on them is not. A trap firing there means stored prompts are leaking or being misused.

![OpenRouter's four provider tiers from 24 December 2026: Provisional, Safety Retention, Standard ZDR tested with canary probes on 1,436 endpoints, and Verified ZDR with quarterly independent audits; 16 models also have TEE endpoints where the provider cannot read the prompt](/blog/openrouter-provider-tiers.svg)

## What a quiet trap does not prove

Here is the limit, and OpenRouter states it plainly in its own announcement: canaries catch a provider that reads or reuses a prompt it was supposed to delete. They cannot prove the prompt was deleted. A provider could store everything, never touch it, and pass every probe while a breach next year exposes the lot. Silence is evidence about use, not about storage.

That is why the new top tier, Verified ZDR, adds a quarterly independent audit. An approved security firm reviews the provider's full request path, mainly through source code, and checks logs, caches, storage, telemetry and cloud configuration. Modal is the first provider audited this way. Major clouds and first-party labs — Google Vertex, Amazon Bedrock and OpenAI are named — can qualify instead through Stripe's vendor security assessment.

Those two routes are not identical. A source-level audit against a specific retention definition answers a narrower question than a general vendor assessment, however stringent — which is why each endpoint shows how it qualified. An audit is also a snapshot; systems change between quarters. The audit checks the plumbing, the canaries check the behaviour in between.

The third layer removes the question. Trusted execution environment endpoints run the model inside sealed hardware the provider cannot read, each request encrypted to a key inside the enclave. Sixteen models have one today, and a TEE request never falls back: if none is available it fails with a 404. Failing closed is correct for a privacy feature, and rarer than it should be.

OpenRouter also runs fingerprinting probes to check an endpoint serves the model it advertises and is not quietly proxying another company's API — a different question from retention, but a related one: is the thing you routed to the thing you think it is?

## The tiers, and the trade-off inside them

From today every provider sits in one of four tiers. Provisional providers are new or unverified, excluded from the default router and off unless you opt in. Safety Retention providers may keep prompts only to detect and prevent abuse, never for training. Standard ZDR is self-attested deletion, now tested continuously with canaries and fingerprinting. Verified ZDR adds the audit or assessment on top.

Existing zero-data-retention users stay on Standard. Moving to Verified-only is opt-in, because it shrinks the pool of endpoints. Stronger assurance costs routing choice — price, speed, availability. That trade-off was always there; it was invisible while every provider carried the same label. Now it has a switch.

## What to do with this

If you route prompts through any aggregator, three habits follow from how this system is built.

First, match the tier to the data, not the project. Public documentation and customer records should not travel under the same setting; enforcement can be set per account, per API key, or per request.

Second, remember what each layer proves. Canaries detect use after the fact. Audits inspect the system at a point in time. Enclaves prevent reading in the first place. For genuinely sensitive work, prevention beats detection, and the 404-on-no-TEE behaviour is what prevention looks like in an API.

Third, keep real secrets out of prompts regardless. OpenRouter's traps work because they are zero-privilege and single-use; the credential in your `.env` file is neither. We wrote yesterday about [a credential stealer that shipped through a project's own release pipeline](/blog/trusted-publishing-published-a-credential-stealer/) — the common thread is that identity claims ("this came from our workflow", "we delete your data") are only as good as the checks behind them.

None of this proves deletion in the strong sense; negatives are hard to prove about someone else's computers. What changed is that one large router stopped treating the promise as the end of the conversation, and built instruments that each cover a different way it can fail. Other providers will be asked why they have not.

## Sources

- OpenRouter, ["How OpenRouter Tests and Audits Inference Providers"](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/), 21 December 2026

Endpoint counts, tier definitions and dates above are as stated in OpenRouter's announcement; the company has not published canary hit rates, so how often traps fire in practice is not yet public.
