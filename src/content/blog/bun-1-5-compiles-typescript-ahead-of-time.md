---
title: "Bun 1.5 compiles TypeScript ahead of time. Your types finally pay rent"
description: "Bun 1.5 adds bun compile, an ahead-of-time compiler that turns TypeScript and npm packages into a native executable. Claude Code already ships this way. Here is where it helps a small team, and where it does not."
pubDate: 2026-12-21
author: "Abdul Rasheed Talal"
tags: ["bun", "typescript", "javascript", "compilers", "software-development"]
---

For years, TypeScript types have been documentation the runtime throws away. You write `balance: number`, the compiler checks it, and then the types are stripped before anything runs. The program that executes knows nothing about them.

Bun 1.5, released on 18 December 2026, changes that bargain. Its new `bun compile` command is an ahead-of-time (AOT) compiler: it type-checks your TypeScript, uses those types to lay out objects in memory the way a struct works in Go or Rust, and produces a native executable. npm packages, CommonJS, proxies and `any` are all supposed to keep working. The usual advice when a JavaScript program starts too slowly or eats too much memory — rewrite it in Go or Rust — now has a second option: compile the code you already have.

## The numbers, and whose numbers they are

These are Bun's own measurements, on Linux x64, and should be read that way. A compiled Express server reached its first response in 22 ms, against 78 ms on Bun's just-in-time (JIT) compiler and 112 ms on Node.js 26. Peak memory under load was 53 MiB compiled, 88 MiB on the JIT and 98 MiB on Node. That is the 3.5x faster startup and 39% less memory in the headline.

![Bar chart: Express startup time and peak memory for Node.js 26, Bun 1.5 JIT and bun compile, from Bun's own Linux x64 benchmarks](/blog/bun-1-5-aot-benchmarks.svg)

The stronger evidence is not a benchmark. It is a production user. Claude Code switched from Bun's JIT to the AOT compiler in v2.1.339, and Bun reports 40% less memory, 40% less CPU, 20% faster startup and a 22% smaller binary, measured on interactive sessions under 19 hours old. A benchmark can be tuned. A widely used CLI shipping the compiler to its users is harder to fake.

Why does compiling early help this much? Every time a JavaScript program starts, the engine parses the source, interprets it, and JIT-compiles the hot parts — then throws that work away when the process exits. `bun compile` does it once, at build time: no source to parse, no profiling data in memory, no compiler competing for CPU, and no JIT in the executable for attackers to exploit.

Types can lie, though — TypeScript will let a string wear a `number` label. So the compiler never trusts a type blindly: a mismatched value takes a slower path and returns the same result `bun run` would. `--explain` lists the lines where it could not prove a type, worst first, so you can see where your `any`s cost you.

## Where AOT loses

The release post is unusually honest about the trade-offs, which makes the rest of it easier to believe.

A warmed-up JIT still wins on long-running, untyped code. After 20 seconds of warm-up and 100,000 requests, compiled Express was 11% slower than Bun's JIT, and Fastify 20% slower. AOT wins the cold start and the memory bill; the JIT, given time to watch your program actually run, can still win steady-state throughput.

The constraints are practical, not theoretical. You can only build for the platform you are building on — no cross-compilation. Type errors fail the build. The executable defaults to production and does not read `.env` or `bunfig.toml`. Files read through `node:fs` are not included unless you embed them with `--asset`. Dynamic imports only load code that was in the build. Packages that hook the module loader or patch built-ins do not work, including OpenTelemetry's auto-instrumentation. If your observability depends on that, `bun compile` is not ready for you, whatever the benchmarks say.

The same release also folds a type checker, linter and formatter into the Bun binary, and `Bun.serve()` and `bun build` now default to production mode — a breaking change worth checking before anyone runs `bun upgrade` on a deploy pipeline.

## What this means for a four-person team in Bhakkar

Most of what we ship does not need this yet, and saying so is part of the point. [QuickCards](https://quickcards.bytellia.com) is a static site on Cloudflare; there is no server process to start faster. [Web PDF](https://pdf.bytellia.com) runs in the browser, where files stay on the user's machine. This site is Astro output. AOT compilation solves a problem — cold starts and memory in long-lived or frequently-started processes — that static hosting already solved for us by having no process at all.

Where it gets interesting is the next thing a small team usually builds: a small API, a CLI for a client, a background worker. Those are exactly the shapes AOT suits. A compiled binary is also a simpler thing to hand a client than "install Node, then install these packages" — one file, no runtime to manage, and 19.4 MB for a trimmed hello world by Bun's count. For a team of four co-founders that cannot afford a platform engineer, fewer moving parts on a client's machine is worth real money.

There is a quieter lesson in `--explain`. Sloppy types used to cost nothing at runtime, so nobody paid to fix them. Now a vague type shows up as a slower line in a report — the cost becomes visible, so it gets managed. MediCore, the hospital system we are building specification-first, already treats precise statements of rules as the work itself. `bun compile` is the same idea from the compiler side: say exactly what the data is, and the machine can use the statement.

We will not be recompiling anything this week. But when we next write a server or a tool that starts often and runs briefly, the first question will not be which language to rewrite it in. It will be whether the TypeScript we already have compiles well enough. That is a new question, and a cheaper one.

See what we build on our [services page](/services/), or read [who we are](/about/).

*Sources: [Bun 1.5 release post](https://bun.sh/blog/bun-v1.5) — benchmarks, Claude Code figures, compiler limits and breaking changes, read 21 December 2026. All performance figures are Bun's own measurements on Linux x64; the interpretation and team experience are ours.*
