---
id: route-difficulty-score-checked-by-chemists
title: A measure of how hard a molecule is to make, checked against chemists
short: A score that estimates how difficult a molecule is to synthesise, calibrated against expert ratings instead of only against a formula.
field: biology
tags:
- synthetic accessibility
- synthesis
- chemistry
- scoring
difficulty: 34
benchmark: needed
status: open
reviewed: false
unlocks: Design teams could use one agreed difficulty score in their meetings, so that the same molecule gets the same rating in every project.
target:
- metric: Rank agreement with expert chemists' difficulty ratings on held-out molecules
  goal: Spearman ρ ≥ 0.7
- metric: Agreement with the number of steps in a route found by an open planner on held-out molecules
  goal: Spearman ρ ≥ 0.6
- metric: Time to score 100,000 molecules, one 8-core laptop CPU
  goal: ≤ 5 min
compute: Collecting and rating a calibration set needs a few CPU-days of planning and a modest expert effort. The score runs on a laptop.
starting_points:
- name: RDKit
  url: https://www.rdkit.org
  note: Open toolkit with a widely used synthetic accessibility score as a baseline.
- name: AiZynthFinder
  url: https://github.com/MolecularAI/aizynthfinder
  note: Open planner whose route lengths can serve as a reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chemists often ask whether a molecule is easy to make, and the answer shapes which designs go ahead. Current scores give a number quickly, but most were built by fitting to molecule databases, not to what chemists actually think. Two scores can disagree strongly on the same molecule, and neither is anchored to how hard the work really is.

Expert judgement is the standard, but it is slow and varies between chemists. Route planners give a second view, with route length as a proxy, but they depend on the stock list and the reaction rules they know. Any score built from one source inherits that source's bias.

The problem asks for an open difficulty score that is calibrated against expert ratings and planner route lengths, and that can be run on any molecule in seconds. It should report its own uncertainty, and it should say when a molecule is outside the range it was calibrated on.

## Why it matters

Medicinal chemistry and process teams use difficulty scores to compare design options and to prioritise synthesis. On day one, a team would score a set of candidate molecules and rank them, with the score as a first input to the decision.

## The benchmark

Status: **needed**.

Reference values are difficulty ratings from a panel of expert chemists on a held-out set of molecules, and route lengths from an open planner with a fixed stock list. Molecules are held out by scaffold, and a blind set rated after the score is frozen gives the final score. The harness reports rank agreement with each reference, and runtime on one 8-core laptop CPU.

## What exists today

The commonly used synthetic accessibility scores run fast and are open, and they capture a broad sense of complexity. Their agreement with expert judgement is moderate, and they are known to rate some reactive or unusual molecules poorly. Planner-based scores are closer to practice but depend on the planner's setup and cost more to compute.

## Where to start

Collect expert difficulty ratings on a diverse molecule set, and combine the baseline score with features from the planner's route search. Fit a calibrated ranking model, and hold out scaffolds in all tests. Report the uncertainty of each score, and flag molecules where the baseline and planner disagree strongly.

## What counts

Full credit needs the expert agreement, planner agreement and runtime targets on the blind set. Partial credit goes to a score that meets the expert agreement target and reports where it disagrees with the planner.
