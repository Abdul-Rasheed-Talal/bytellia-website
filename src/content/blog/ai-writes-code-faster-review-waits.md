---
title: "AI writes code faster. Review is where it now waits"
description: "LinearB analysed 8.1 million pull requests. AI pull requests merge far less often and wait far longer for review. What a three-person team in Bhakkar does about that."
pubDate: 2026-12-19
author: "Abdul Rasheed Talal"
tags: ["ai", "software-development", "code-review", "engineering"]
---

The argument about AI and developers usually starts in the wrong place. People ask whether a model can write a function. That question was settled a while ago. The harder question, and the one showing up in the data now, is what happens after the code exists: who reads it, who trusts it, and how long it sits waiting.

LinearB's 2026 Software Engineering Benchmarks Report is a useful place to look, because it measures merged work rather than demos. The report covers 8,109,244 pull requests from 4,813 teams in 42 countries. Three numbers from it are worth sitting with.

First, AI pull requests merge within 30 days **32.7%** of the time, against **84.4%** for unassisted work. Second, agentic pull requests wait **17.6 hours** at the 75th percentile before a reviewer picks them up, against **3.4 hours** for unassisted ones. Third, AI-assisted pull requests run to **408 lines** at the 75th percentile, against 157 lines for unassisted work.

Read together, those numbers describe a queue, not a coding problem. Generation got cheap. Attention did not. A change that is two and a half times larger, written by a tool nobody on the team quite owns, lands in a reviewer's list and stays there. Then, when review finally starts, LinearB found AI-assisted changes clear review *faster* than manual ones — 3.2 hours against 4.2. The largest changes receive the least reading. That is the part that should worry people, more than any benchmark score.

![Diagram: AI code generation is fast, review pickup is the bottleneck, merge rate drops](/blog/ai-review-bottleneck.svg)

## Why this matches what we see

We are three people in Bhakkar building [QuickCards](https://quickcards.bytellia.com), [Web PDF](https://pdf.bytellia.com), and a hospital management system called MediCore. We use AI tools every day, and the pattern above is familiar in miniature.

When a change arrives as one large, confident block, review slows down even in a team of three. Nobody wants to be the person who waved through 400 lines they only skimmed. When the same work arrives as a small, named piece — one module, one task, tests attached — it moves. Our MediCore work is organised exactly that way: written specification first, then backend, frontend, tests, and review as separate steps, each merged only when its checks pass. That structure was not designed for AI. It was designed because a final-year hospital system has to be defensible in a viva. It turns out to be the same structure that makes AI-written code reviewable.

There is a second lesson in the LinearB data that gets less attention. AI contributions refactor far less: at the 75th percentile, 37% of an unassisted pull request modifies existing code, against 22% for AI-assisted and 17% for agentic work. Models prefer adding new paths to improving old ones. Left alone, a codebase grows sideways — more files, more parallel ways of doing the same thing — while the original rough edges stay. Anyone who has maintained a product for a year knows that is where the real cost lives.

## What we would tell a small team

None of this argues against using AI. It argues for spending the saved time where the bottleneck moved.

Keep changes small enough to hold in your head. LinearB has long used roughly 300 lines as that line; AI-assisted work routinely crosses it, so split before you open the pull request, not after a reviewer complains.

Write the specification before the code, even briefly. A reviewer who can compare code against a stated intention reviews faster and catches more than one reading code cold. This is the single habit that has helped us most.

Make tests part of the change, not a follow-up. A green test suite does not prove a change is right, but it gives a reviewer something to trust besides the author's confidence — and with AI authorship, confidence is the one signal that means nothing.

Finally, measure merging, not generating. Lines produced and tokens spent are easy to count and almost useless. Time from opening a change to merging it, and how often changes merge at all, tell you whether the tool is helping.

## The honest caveat

LinearB's dataset comes from organisations that already measure delivery, and its AI classification depends on detecting AI involvement from git signals, so some AI-assisted work is probably counted as unassisted. The relationships are correlational. We are not treating 32.7% as a law of nature.

But the direction is hard to argue with, and it matches our own small sample: AI did not remove the developer's job. It moved it — from typing code to specifying, reviewing, and deciding what should exist. Teams that reorganise around that will ship more. Teams that only generate faster will build a longer queue.

*Sources: [LinearB 2026 Engineering Benchmarks](https://linearb.io/library/engineering-benchmarks-and-research) and [LinearB, AI in software development: what the 2026 data shows](https://linearb.io/library/ai-in-software-development). Figures are LinearB's; the interpretation and team experience are ours.*
