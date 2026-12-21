---
title: "Anthropic's Rattle asks for proof, not just tests"
description: "Anthropic released Rattle, a Rust-like language that proves programs correct down to the executable's bytes. It is not production-ready. The idea behind it still matters for small teams."
pubDate: 2026-12-20
author: "Abdul Rasheed Talal"
tags: ["ai", "programming-languages", "formal-verification", "rust", "software-development"]
---

A test tells you a program behaved on the inputs you tried. It says nothing about the input you forgot.

That gap is the whole pitch of Rattle, a programming language Anthropic published on GitHub on 17 December 2026. Rattle looks like Rust. Its functions carry written contracts — what must be true before a function runs, and what it guarantees when it returns — and the compiler has to prove those contracts hold, all the way down to the bytes of the x86 executable that runs on the processor.

Anthropic states the reason plainly in the repository README: formal verification, it argues, becomes critical "when LLMs write most code", and the design is meant to scale as models get better at producing the proofs. That sentence is worth more attention than the star count. If models write more of the code, somebody still has to establish that the code is right. Rattle's answer is to move that job from a human reviewer reading lines to a checker verifying a contract.

## How the proof chain works

In Rattle, contracts are written in a proof assistant called AnTT, which ships in the same repository. The README's example is a vector accessor with no bounds check at all. That sounds reckless until you read the contract: every caller must prove the index is inside the vector before the program compiles. The check did not disappear. It moved from run time to proof time, and it now covers every caller, not just the ones a test happened to exercise.

From there, contracts become proof obligations over the compiler's intermediate representation, and each backend that lowers that representation to an x86 Linux executable must prove it preserved the program's meaning. The chain ends at a formal model of an x86 processor and Linux processes, written in Lean and AnTT. Anthropic says Linux boots on that model and runs GCC, Python, Java, nginx and Doom.

![Diagram: a Rattle contract becomes proof obligations, a verified backend lowers them to an x86 executable, and the proof ends at a tested processor model](/blog/rattle-proof-chain.svg)

The demos are not toys. A verified zlib decompressor runs about 1.5 times as fast as libdeflate in what Anthropic calls a preliminary benchmark, with three implementations meeting the same 500-line specification. A verified ray tracer is proved from the physics down to floating point, SIMD and threads. AnTT has translated and checked over 230,000 theorems from Lean's Mathlib library. Speed claims for compilation — ten times faster debug builds than Rust, under 100 milliseconds from edit to binary — are stated as aims, not measured results, and should be read that way.

## Read the warnings before the demos

The first lines of the README are a warning, and they deserve to be quoted in spirit if not in full: research preview, not maintained, not accepting contributions, not security audited. Both Rattle and AnTT have known holes. Anthropic says not to use either for production.

The limits go deeper than status. The surface language has no defined semantics yet, so the step from source code to intermediate representation is trusted rather than proved. The proofs end at a model of the processor, and that model's match with real hardware is tested, not proved. It assumes the processor and kernel have no bugs and nobody is tampering with the program's memory. Rattle supports only x86-64 Linux, without glibc, assumes a Bazel monorepo, and has no package registry.

None of that makes the work small. It makes it research. A team that adopted Rattle for a client product this month would be building on a toolchain its own authors tell them not to use in production.

## What a four-person team in Bhakkar takes from it

We are not going to rewrite [QuickCards](https://quickcards.bytellia.com) or [Web PDF](https://pdf.bytellia.com) in a research language. Those products need to load fast, rank in search, and stay maintainable by four co-founders in Bhakkar. A greeting-card template does not need a proof.

But we already work on the problem Rattle is aimed at, in a cheaper form. MediCore, the hospital management system we are building as a final-year project, is written specification first: each module's rules are written down and approved before code exists, then built in small pieces with tests attached. A billing rule or a prescription rule in a hospital system is exactly the kind of statement that should not depend on whether someone remembered to test an edge case.

Rattle sharpens a question we can use today, without adopting it: for each rule that matters, have we written it as a contract precise enough that a machine could check it, or only as a paragraph a person interprets? Most of our specs are still paragraphs. Tests then sample the paragraph. Where the rule is arithmetic — totals, quantities, refunds — a contract-style statement plus property-based tests gets part of the way to what Rattle does fully. Where the rule is judgement, no proof will save us, and pretending otherwise would be dishonest.

That last point is the honest limit of the whole approach. A proof shows the program meets its contract. It cannot show the contract was the right one. Anthropic's own open questions include how to make contracts readable to people who do not know AnTT. If the contract is wrong, or nobody on the team can read it, a verified program is just a very confident mistake.

## Where this leaves us

Rattle will probably not be the language small teams ship in next year. It may not be maintained long enough to find out. What it does show is a direction: as generating code gets cheaper, the scarce skill becomes stating exactly what the code must do, in a form something other than the author can check.

We can practise that skill now, in specifications and tests, on the tools we already ship. See what we build on our [services page](/services/) or read [who we are](/about/). The proof checker can wait. The habit cannot.

*Sources: [anthropics/rattle on GitHub](https://github.com/anthropics/rattle) — README, threat model and demos, read 20 December 2026. All Rattle figures and status claims are Anthropic's own, from that repository; the interpretation and team experience are ours.*
