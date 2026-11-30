---
# Copy this file to problems/<id>.md. Files starting with "_" are ignored.
id: your-problem-id            # lowercase-hyphenated, must match the file name
title: The tool, in a few words
short: One sentence a curious non-specialist understands.
field: chemistry               # an id from fields.yml
tags: [keyword, keyword]
difficulty: 60                 # 1 (a weekend) to 100 (a field has tried for decades). An estimate.
benchmark: needed             # needed | draft | ready  (ready only once benchmarks/<id>/ is merged)
status: open                   # open | solved
unlocks: What a field could do on the day this exists.
target:                        # every line must be measurable: a comparator and a number, or a pass/fail test
  - metric: What is measured, against what reference
    goal: The bar to clear
  - metric: Cost, on stated hardware
    goal: The bar to clear
compute: Roughly what an attempt needs (GPU-hours, memory, data generation).
starting_points:
  - name: An existing code or paper
    url: https://example.org
    note: Why it's a good place to start.
proposed_by: your-github-handle
added: 2026-12-01
---

## The short version

Three or four short paragraphs. What the problem is, why it's hard, and what is being asked, for a reader who is curious but not a specialist. No jargon without a one-line explanation.

## Why it matters

Who would use this, and what would they do with it on day one.

## The benchmark

Status: **needed**. How results will be checked: reference data and where it comes from, the blind set, reference hardware, what the harness measures.

## What exists today

The best current tools and how far they get, without claiming numbers you can't cite.

## Where to start

Concrete routes worth trying.

## What counts

What meets the target, and what partial results earn credit.
