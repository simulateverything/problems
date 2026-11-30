---
id: reinterpret-lhc-searches-any-model
title: Automatic reinterpretation of LHC searches for any new model
short: Experiments publish their searches for new particles in a limited set of models, and this tool tests any new model against all of them automatically.
field: particle
tags:
- recasting
- lhc searches
- reinterpretation
- bsm
- collider
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: A theorist could check a new model against the full set of published LHC searches in one run, which would replace weeks of manual checks for each idea.
target:
- metric: Fraction of signal regions where the predicted signal efficiency agrees with the experiment's published efficiency map within 10 % relative, on 10³ fresh signal points of two benchmark models
  goal: ≥ 90 %
- metric: Agreement of the excluded-or-not decision at 95 % confidence with the published limit, on the same fresh signal points
  goal: ≥ 95 % of points
- metric: Wall time to test the full search set for one model point, one 64-core CPU node
  goal: ≤ 10 min
compute: A CPU cluster, the published analysis implementations or efficiency maps of the searches, and a fast event generator for the new model. An attempt is a year or more of work by a team.
starting_points:
- name: Rivet
  url: https://rivet.hepforge.org
  note: A framework for preserving and reusing collider analysis code, used in many reinterpretation studies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The large collider experiments publish searches for new particles, with the event selections, the signal regions and the resulting limits. A limit is valid only for the model that was tested, and a new model with different particles and decays usually cannot be checked directly. Reinterpreting a search for a new model means reproducing its selection on the new model's events.

This is done by hand for each model and each search, and it takes weeks. Experiments publish some efficiency maps and recasting tools, but these cover only some models and searches. Errors in the selection, or in how the signal regions are combined, can change whether a model is excluded.

The task is to build a tool that takes any new model, runs its events through the published searches, and gives the exclusion decision of each search, checked against the published limits.

## Why it matters

Theorists and phenomenology groups use reinterpretation to decide which new models are still allowed by the searches. On day one, a group could enter a new model and see which searches exclude it, with the results compared to the published limits of the closest model.

## The benchmark

Status: **needed**.

The reference is the published efficiency maps and limits of the searches used, which are public for the chosen searches. Two benchmark models are used, and fresh signal points are generated after the tool is frozen, so the tool cannot be tuned to them. The harness reports the agreement of the efficiencies and of the exclusion decisions with the published values.

Timing is measured on one 64-core CPU node for the full search set.

## What exists today

Several public recasting tools reproduce selected searches for many models, and they are used in published reinterpretations. Their coverage varies from search to search, and they often need manual setup for each model. A tool that covers a full search set and is checked against the published limits for arbitrary models is not yet established.

## Where to start

Pick one published search with a public efficiency map, and build a tool that reproduces its signal regions for a benchmark model. Check the efficiencies against the map, then add more searches of the same type. Test the exclusion decisions against the published limits for two benchmark models. Extend the coverage step by step, and run the final test on signal points generated after the tool is frozen.

## What counts

A solution meets the target if its efficiencies agree for at least 90 % of signal regions, its exclusion decisions agree for at least 95 % of points, and it meets the timing goal. Partial credit is given for a tool that reproduces a set of searches for one benchmark model, with the coverage reported.
