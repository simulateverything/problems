---
id: mass-transfer-stability-criterion
title: Fast criterion for when mass transfer between stars is stable
short: A quick rule that tells a binary simulation whether one star can safely pour mass onto its partner, or whether the pair will merge instead.
field: astrophysics
tags:
- mass transfer
- binary stars
- stability
- criterion
- stellar evolution
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Binary evolution codes could decide the fate of every mass-transfer episode from a single validated rule, instead of using rules that disagree with detailed models.
target:
- metric: Fraction of detailed binary models classified correctly by the criterion (stable or unstable), on a held-out set
  goal: ≥ 90 %
- metric: Evaluation time per binary state, one CPU core
  goal: ≤ 10 µs
- metric: Agreement of the critical mass ratio with detailed models at the held-out points, mean absolute error
  goal: ≤ 0.1
compute: Building the criterion needs a set of detailed binary evolution runs that exist in the literature or can be generated with public stellar codes. Fitting is cheap.
starting_points:
- name: MESA
  url: https://docs.mesastar.org
  note: A public stellar evolution code that can generate detailed binary models with mass transfer.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a star grows large enough to fill its Roche lobe, mass flows through the inner point to its companion. If the flow is stable, the orbit widens and the binary survives. If it is unstable, the donor loses too much mass too fast, and the pair may merge or form a common envelope.

The boundary between stable and unstable depends on the donor's internal structure and on how the orbit responds to the lost mass. Population codes use simple rules for this boundary, and many of those rules were calibrated on a small set of models. The rules disagree with detailed models in some regions.

The problem asks for a criterion that tells stable from unstable mass transfer across the range of masses, evolutionary stages and mass ratios that binary models cover. It must match detailed models on held-out cases and must be fast enough for population work.

## Why it matters

Population modellers need the boundary to decide which binaries merge and which survive. Errors in the boundary change predicted merger rates and the fraction of systems that form X-ray binaries.

## The benchmark

Status: **needed**.

Reference classifications come from detailed binary evolution runs with a public stellar code, at conditions the criterion was not fitted to. The benchmark keepers hold back a set of models, chosen after the criterion is frozen. The harness reports the fraction classified correctly on that set and the critical mass ratio error, and times evaluation on the stated CPU core.

## What exists today

Population codes use a few established rules, most derived from analytic arguments or from small sets of detailed models. These rules capture the main trends but differ from detailed models in parts of the parameter space, particularly for giant donors with deep convective envelopes. The size of these differences in predicted merger rates is not well mapped.

## Where to start

Generate detailed mass-transfer models over a grid of donor masses, evolutionary stages and mass ratios. Label each as stable or unstable. Fit a simple boundary in a few well-chosen variables, and compare it with the analytic rules in common use. Check the classification on held-back models and report where the criterion fails. Publish the rule, the models and the code.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a criterion that meets the classification line for one donor type, and to a documented comparison with the analytic rules.
