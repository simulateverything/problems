---
# Copy this file to problems/<id>.md. Files starting with "_" are ignored.
id: your-problem-id            # lowercase-hyphenated, must match the file name
title: The tool, in a few words
short: One sentence a curious non-specialist understands.
field: chemistry               # an id from fields.yml
tags: [keyword, keyword]
difficulty: 60                 # 1 (a weekend) to 100 (a field has tried for decades). An estimate.
judge: wanted                  # wanted | draft | ready  (ready only once judges/<id>/ is merged)
status: open                   # open | solved
unlocks: What a field could do on the day this exists.
target:                        # every line must be measurable by a judge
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

## In plain words

Three or four short paragraphs. What the problem is, why it's hard, and what is being asked, for a reader who is curious but not a specialist. No jargon without a one-line explanation.

## Why it matters

Who would use this, and what would they do with it on day one.

## The judge

Status: **wanted**. How results will be checked: reference data and where it comes from, the blind set, reference hardware, what the harness measures.

## What exists today

The best current tools and how far they get, without claiming numbers you can't cite.

## Where to start

Concrete routes worth trying.

## What would count

What meets the target, and what partial results earn credit.
