---
id: direct-detection-operator-recast
title: Recasting direct-detection limits for general dark matter operators
short: Direct-detection experiments search for dark matter by its rare collisions with atomic nuclei, and this tool turns their published limits into limits on many new interaction types.
field: particle
tags:
- dark matter
- direct detection
- recast
- nuclear response
- effective operators
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could check a new dark matter model against all published direct-detection limits in minutes, without rerunning any experiment.
target:
- metric: Ratio of the recast event rate to the reference rate for the standard spin-independent and spin-dependent operators, across 10³ fresh parameter points
  goal: within 1 % of 1
- metric: Agreement of the recast exclusion limit with the published limit of one reference experiment, measured as the fractional difference in the cross-section limit at fixed mass
  goal: ≤ 5 %
- metric: Wall time to recast the limits of 10 experiments for one operator, one 64-core CPU node
  goal: ≤ 5 min
compute: A workstation and a table of published experimental information such as exposures and efficiencies. An attempt is a few weeks of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Direct-detection experiments look for dark matter particles that hit an atomic nucleus in a detector and make it recoil. Each experiment publishes a limit on one type of interaction, usually the simplest one. Many models predict other interactions, described as effective operators, which change how the recoil rate depends on the nucleus and its spin.

To compare a new model with the data, the rate for each operator must be computed with the correct nuclear response, which depends on the target element. Then the published efficiencies and exposures of each experiment must be combined. These steps are easy to get wrong, and each study tends to rebuild them from scratch.

The task is to build a tool that takes a set of effective operators, computes the nuclear response for several targets, and recasts the published limits of several experiments into limits on each operator.

## Why it matters

Dark matter theorists use these limits to test models. On day one, a group could enter a new operator and see which experiments exclude it, with the limit drawn against the published curves.

## The benchmark

Status: **needed**.

The reference is the published limit of each experiment for the standard operators, and reference rate calculations for the standard nuclear response. The harness uses fresh parameter points that were not used to build the tool. It reports the rate ratio and the difference from the published limits.

Timing is measured on one 64-core CPU node for ten experiments and one operator.

## What exists today

Several public tools compute nuclear responses and recast direct-detection limits for common operators, and they are used widely. Coverage of the full set of operators, and of the newer experiments, varies. A single tool that handles general operators and many experiments, and that is checked against the published limits, is not yet complete.

## Where to start

Start with the standard spin-independent operator, and reproduce the published limit of one experiment from its public efficiency and exposure. Then add the spin-dependent operator and check its nuclear response for two target elements. Extend to more operators using the standard tables of response functions, and check each step against the published limits. Test the tool on parameter points not used during development.

## What counts

A solution meets the target if its rate ratio is within 1 % of 1, its recast limits agree with the published limits within 5 %, and it meets the timing goal. Partial credit is given for a tool that reproduces the standard operators, with the other operators reported.
