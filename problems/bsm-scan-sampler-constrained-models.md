---
id: bsm-scan-sampler-constrained-models
title: Efficient sampling of constrained new-physics parameter spaces
short: Models with many parameters are hard to explore, and this tool finds the regions that agree with all data while spreading its samples evenly across them.
field: particle
tags:
- parameter scan
- sampling
- bsm
- mcmc
- constrained models
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Model builders could map the full allowed region of a new-physics model, with the data constraints included, rather than sampling a small corner of it.
target:
- metric: Fraction of samples that pass all constraints of the reference global likelihood, on a model with 20 free parameters
  goal: ≥ 50 %
- metric: Effective sample size per evaluation of the full likelihood, compared with the reference sampler on the same model
  goal: ≥ 3 times the reference
- metric: Total wall time to collect 10⁵ independent samples, one 64-core CPU node
  goal: ≤ 24 h
compute: A CPU cluster and the full likelihood of a global new-physics fit with its experimental constraints. An attempt is a year or more of work by a team.
starting_points:
- name: GAMBIT
  url: https://github.com/GambitBSM/gambit
  note: A global fitting framework with the likelihood machinery and scanners that a new sampler would be compared against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A new-physics model with many free parameters has a large space of possible values. Most of this space is ruled out by existing data, and the allowed region can be thin, irregular and split into pieces. Each point needs a full evaluation of the likelihood from many experiments, which can be slow.

Standard scanners sample this space with random or Markov chain steps. In a thin, irregular region, most steps are rejected, and the samples cluster in a few places. This gives a misleading picture of the allowed model space. The sampler must spend its evaluations where the allowed region is, and it must spread its samples so that each part of the region is represented.

The task is to build a sampler that finds and maps the allowed region of a constrained model with many parameters, and that uses far fewer likelihood evaluations than the reference scanner for the same result.

## Why it matters

Model builders and fitting teams use these scans to show what is still allowed and to predict signals. On day one, a group could run the sampler on its own model and compare the allowed region with the reference scan.

## The benchmark

Status: **needed**.

The reference is a scan of the same model with a standard scanner, using the full likelihood of a global fit framework. A model with 20 free parameters is generated, and a fresh set of constraints is used for the final check, drawn after the sampler is frozen. The harness reports the fraction of allowed samples, the effective sample size per evaluation, and the total time on one 64-core CPU node.

## What exists today

Global fit frameworks include several scanners, and these are used in published studies of supersymmetric and other models. They are reliable but need many evaluations for thin regions. Adaptive and nested methods have improved coverage in some cases, but no open sampler has yet shown a clear and general efficiency gain on models with many constrained parameters.

## Where to start

Set up a reduced model with a few constraints and a reference scanner, and measure the fraction of allowed samples and the effective sample size. Then try an adaptive sampler that refines its proposal in the allowed region, and compare the two at the same number of evaluations. Extend to more parameters and constraints, and check that the samples cover all the allowed pieces. Test on a set of constraints added after the sampler is frozen.

## What counts

A solution meets the target if its allowed fraction, efficiency gain and total time all meet the goals. Partial credit is given for a sampler that meets the efficiency gain on a reduced model, with the full model reported.
