---
title: "A model wrote kernels for a chip it had never seen. That changes who can ship silicon"
description: "OpenAI says its models, given only documentation, tuned a kernel for Etched hardware to 97% of roofline in 28 hours. The figures are OpenAI's own. The bottleneck they point at is real."
pubDate: 2026-12-22
author: "Abdul Rasheed Talal"
tags: ["ai", "inference", "kernels", "etched", "openai", "software-development"]
---

A new chip is useless on the day it comes back from the fab. Not because the silicon is slow, but because almost no software runs well on it yet. Someone has to write the kernels — the low-level routines that move data through the hardware in the order it likes — and that someone is usually a handful of specialists.

On 18 December 2026, OpenAI reported handing that job to its own models. Given documentation for Etched's programming model and architecture, the models built a Kimi-K3 Gated MLA kernel from scratch and tuned it to 97% of roofline in 28 hours. Roofline is the estimated performance ceiling for a workload, set by the chip's compute and memory-bandwidth limits. So 97% does not mean 97% faster than something. It means one kernel running close to as fast as that hardware should allow, with outputs matching a reference implementation at a cosine similarity above 0.999.

The detail that matters is the starting point. OpenAI says Etched's architecture and programming environment were not in the models' training data. If that holds, the models were not recalling a known kernel pattern for a familiar GPU. They were reading documentation for an unfamiliar target, writing code, measuring what happened, and iterating — the loop a kernel engineer runs, compressed into a day and a bit.

## The second result is the harder one

Writing a kernel from scratch against a ceiling is one test. Improving code that experts already tuned is another, and OpenAI ran that one too.

Starting from a Kimi-K3 implementation already optimised by expert kernel engineers and AI agents, the models raised prefill throughput per chip by 14.2% in 30 hours, again with cosine similarity above 0.999. Prefill is the phase where a model reads the prompt before answering, and it gets more expensive as context windows grow, so a double-digit gain there is not a rounding error.

Decode — generating the output — improved unevenly. For DeepSeek-V3.1 671B, OpenAI reports decode gains of 27% at concurrency 1, 49% at concurrency 16, and 116% at concurrency 256, with KL divergence at or below 0.015 in each case. A Kimi KDA decode kernel at concurrency 8 improved 21.25% over the engineer-optimised baseline.

![Bar chart of OpenAI's reported Etched results: a from-scratch kernel at 97 percent of roofline, prefill up 14.2 percent, and DeepSeek-V3.1 decode gains of 27, 49 and 116 percent at concurrency 1, 16 and 256](/blog/models-write-kernels-for-unseen-silicon.svg)

That spread, 27% to 116%, is worth more attention than the headline. The gain depends heavily on how many requests the system handles at once, and OpenAI published no absolute throughput figures, so none of these numbers can be turned into tokens per second or compared against other hardware.

## Read the caveats before the conclusion

Every figure above is OpenAI's. The company calls them early results, Etched confirmed the collaboration without restating the numbers, and no independent benchmark has been published. OpenAI does not name which model did the work, how much compute the 28-hour and 30-hour runs consumed, or how much human supervision sat behind them. Twenty-eight hours of wall-clock time is not the same claim as twenty-eight hours of cheap, unattended compute, and the post does not let you tell the difference.

The accuracy checks are also narrower than they sound. Cosine similarity above 0.999 and KL divergence at or below 0.015 say the outputs stayed close to a reference on the tests run. They do not say the kernel is correct on inputs nobody tried. Fast and almost-right is a known failure mode in numerical code, and it is exactly the kind that passes a similarity check and fails in production three weeks later.

None of that makes the result empty. It makes it a vendor-reported result on one partner's first-generation hardware, ahead of mass production.

## Why this matters beyond one chip

Kernel engineering has been a quiet tax on every attempt to compete with an incumbent accelerator. The hardware can be excellent and still lose, because the software stack around the incumbent has had years of tuning and the new chip has had months. If models can reliably take a new architecture from documentation to near-ceiling kernels in days, that tax drops. More silicon designs become practical to ship, and the advantage shifts back toward the hardware itself.

It also changes what documentation is for. Etched's programming model had to be described well enough for a model to learn it from text and measured feedback. A chip whose behaviour lives only in the heads of three engineers is now harder to bring up than a chip with precise, complete docs — the docs are, in effect, part of the compiler toolchain. Teams building anything unusual, not just silicon, should take the hint: write the specification as if the first reader will be a model that cannot ask you a follow-up question. Our [earlier post on AI review bottlenecks](/blog/ai-writes-code-faster-review-waits/) made a similar point from the other side — generation got cheap, checking did not.

That is where the human job moves. If a model writes and tunes the kernel, the scarce skill becomes deciding what "correct" and "fast enough" mean: the reference implementation, the accuracy tolerance, the workloads that count, the roofline estimate itself. Those are judgement calls with numbers attached, and they are harder to automate than the optimisation loop they govern.

OpenAI's claim, stripped down, is that its models learned an unfamiliar machine from its manual and got close to its ceiling in about a day. The next evidence to watch for is boring on purpose: Etched publishing its own figures as the first-generation system scales into mass production, and someone outside both companies reproducing a number. Until then, treat 97% as a promising report from an interested party — and start writing documentation as if a model will be graded on it.

*Sources: [OpenAI, "From better models to faster inference with Etched"](https://openai.com/index/faster-inference-with-etched/), 18 December 2026 — all performance figures, accuracy checks and the training-data claim are OpenAI's, read 22 December 2026. No independent benchmark had been published at the time of writing; the interpretation is ours.*
