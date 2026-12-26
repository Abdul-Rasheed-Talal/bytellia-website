---
title: "128,193 citations point to papers that do not exist. Checking them is a software job"
description: "A Nature study estimates 128,193 hallucinated citations entered four research databases in 2025, and nearly half of a hand-checked sample survived peer review. Reference checking is mechanical. Submission pipelines should run it."
pubDate: 2026-12-26
author: "Abdul Rasheed Talal"
tags: ["ai", "research", "software-development", "verification", "publishing"]
---

"The machinery to identify these fake references is there, but journals and preprint repositories need to start using it." Mathijs de Vaan of UC Berkeley Haas said that about a study he co-authored, published in *Nature* on 23 December. It is a fair summary of the whole problem. The check exists. Almost nobody runs it at the point where it would help.

The study estimates that 128,193 hallucinated citations, references to papers that do not exist, entered four major research databases in 2025 alone. The authors call that figure conservative.

## How you count a paper that is not there

Zhenyue Zhao, Yihe Wang, Toby Stuart, Mathijs de Vaan, Paul Ginsparg and Yian Yin audited 111 million citations drawn from 2.5 million papers published between 2020 and 2025. The sources were arXiv, bioRxiv, the Social Science Research Network (SSRN), and a sample of PubMed Central. For each reference, the team tried to match the cited title against major academic databases and Google Scholar.

Some references never match, even without any AI involved. Typos happen. So do obscure sources and mangled formatting. That unmatched share held steady until late 2022, when ChatGPT arrived, so the researchers used it as a baseline and counted the increase above it as hallucinated. Fake citations then climbed, most steeply from mid-2024. The authors suggest that jump may reflect AI tools gaining better search features, which made their suggested references look more convincing while still inventing some of them.

By the second half of 2025, the excess share of fake references reached 1.71% on SSRN, 0.39% on arXiv, 0.30% in PubMed Central and 0.16% on bioRxiv. Each database was measured against its own baseline, so read those as four separate readings, not a league table.

![Bar chart of the excess share of hallucinated references in the second half of 2025, each database measured against its own pre-2023 baseline: SSRN 1.71 percent, arXiv 0.39 percent, PubMed Central 0.30 percent and bioRxiv 0.16 percent. Source: Nature study reported by UC Berkeley Haas, December 2026](/blog/citations-are-a-check-your-pipeline-can-run.svg)

Small percentages, spread thin. That spread is why the errors survive. The fake references were not piled into a few bad manuscripts. They sat one or two at a time inside otherwise ordinary papers, and by late 2025 the share of papers carrying at least one had risen by 2 to 12 percentage points depending on the database. A reviewer reading for the argument can easily skim past a plausible title in a list of forty.

## Who writes them, who gets the credit

The pattern of who gets credited is worse than the count. Fake citations were more common in solo-authored and small-team papers, and among less experienced researchers. The last authors of papers with fake citations had 24% to 55% fewer prior publications than comparable authors.

The invented references, meanwhile, tended to name real researchers who already have long publication records, and the share of women credited was 26% lower in relative terms than for genuine citations. Yin put the asymmetry plainly in Cornell's report: junior scholars may bear the blame for introducing these errors, while established scholars collect extra credit. De Vaan's version was shorter. "LLMs amplify the bias that is already there."

Some fake titles have also started appearing in Google Scholar and being cited by later papers. Once indexed, an invented reference stops looking invented.

## The gates were never checking this

About 78% of fake citations on arXiv sat in papers that passed the site's pre-posting screen. That screen checks basic scholarly standards. It does not verify references, so passing it says nothing about the bibliography.

Peer review did better and still missed a lot. The team traced bioRxiv preprints into their published journal versions and checked a sample by hand. About 46% of 134 confirmed hallucinated citations were still there in the published papers.

Neither result should surprise anyone who builds software. A gate only catches what it tests. We wrote earlier about [review becoming the bottleneck when AI writes code faster](/blog/ai-writes-code-faster-review-waits/), and the same shape shows up here: generation got cheap, the checking step stayed manual, and the queue of things needing a human eye grew past what humans will actually inspect. Asking reviewers to verify forty references by hand is asking for exactly the 46% survival rate the study measured.

## Treat references like imports

A citation is a pointer. Software teams already know what to do with pointers that may not resolve: check them automatically, early, and show the failures to a person.

For a journal or preprint server, that means checking references at submission. Resolve each cited title, and each DOI where one is given, against the academic indexes that already exist. Send the unmatched ones back to the author before the paper reaches a reviewer. Unmatched does not automatically mean fake: a typo or an obscure source can fail the same test. So the output should be a question for the author, not a rejection. But the author should have to answer it.

The same check belongs anywhere a model produces references for a person to sign: legal filings, grant applications, clinical documents, company reports. The study's authors argue that research, with its citation indexes and layers of editorial review, should be the easiest setting for catching these errors, and that the same mistakes are likely more common and less corrected elsewhere. If your product drafts documents with sources in them, resolving those sources is part of the product, not a favour to the reader.

There is a harder layer underneath, and the authors name it themselves. They counted only citations to titles that do not exist. A real paper cited for a claim it never made passes every existence check, and they expect that kind of error to be more common. Existence is the cheap test. Support is the expensive one, and it still needs a reader, or a model whose judgement you then have to verify some other way.

Start with the cheap test anyway. It is built, it is mechanical, and 128,193 is what a year of not running it looks like.

## Sources

- Zhao, Wang, Stuart, de Vaan, Ginsparg and Yin, ["Large language model use distorts the scientific record with hallucinated citations"](https://www.nature.com/articles/s41586-026-11457-9), *Nature*, 23 December 2026
- UC Berkeley Haas, ["Fake citations are spreading through academic research, and peer review misses nearly half of them"](https://newsroom.haas.berkeley.edu/fake-citations-are-spreading-through-academic-research-and-peer-review-misses-nearly-half-of-them/), 23 December 2026
- Cornell Chronicle, ["AI sometimes gives credit where it's not due in research citations"](https://news.cornell.edu/stories/2026/12/ai-sometimes-gives-credit-where-its-not-due-research-citations), 23 December 2026

The 128,193 figure is the authors' statistical estimate for the four databases above, counting citations to non-existent titles only. They describe it as conservative.
