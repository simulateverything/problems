---
id: knockout-reactions-fast-beam-model
title: Knockout reaction model for fast rare-isotope beams
short: A reaction model that predicts which nucleon is knocked out of a fast rare-isotope beam, and the momentum of what remains.
field: nuclear
tags:
- knockout
- fast-beams
- radioactive-beams
- reaction-theory
- single-particle-structure
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Knockout experiments could be read to get single-particle structure of unstable nuclei, which is hard to measure any other way.
target:
- metric: Single-nucleon knockout cross sections vs. measured values for beams with mass numbers 10 to 60 at energies above 100 MeV per nucleon
  goal: Within 20% for ≥ 80% of cases
- metric: Wall time for a full momentum distribution for one reaction, one 64-core CPU node
  goal: ≤ 2 hours
- metric: 'Test: the model reproduces the measured momentum widths for the reference reactions within the stated uncertainty'
  goal: Pass
compute: Eikonal and structure calculations for each beam and target, with many momenta. Needs a CPU node, wavefunctions of the beam, and measured data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a knockout reaction, a fast beam hits a target and one nucleon is removed. The momentum of the remaining fragment and the cross section reveal the orbit the nucleon came from. Knockout is one of the main ways to probe the structure of unstable nuclei at high energy. The reaction step is usually treated in an eikonal approximation, and it depends on the wavefunctions of the beam and the removed nucleon. Standard models give useful results, but their uncertainties in the reaction step and in the wavefunctions are not always included. The problem asks for a knockout model that predicts cross sections and momentum distributions with a clear error budget, and that is checked against measured data.

## Why it matters

Experimental groups using fast rare-isotope beams would use the model to extract single-particle occupancies from their data. On day one, a user computes the momentum distribution for one knockout reaction and compares it with a measured distribution.

## The benchmark

Status: **needed**.

Reference values are measured single-nucleon knockout cross sections and fragment momentum widths for beams with mass numbers 10 to 60, from published experiments. The benchmark fixes the reactions before the freeze. A held-out set of reactions, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports cross-section agreement, momentum width agreement, and run time on one 64-core CPU node.

## What exists today

Eikonal knockout models with shell-model or mean-field wavefunctions have been used to analyse many experiments. They describe the momentum widths well and the cross sections with a known gap, often attributed to reaction and structure effects. The sizes of these effects are debated. Open tools that include an error budget for all these inputs are not widely used.

## Where to start

Take one published knockout reaction with a well-measured momentum distribution. Compute the distribution with a standard eikonal model and a simple wavefunction for the removed nucleon, and compare the width with the data. Vary the wavefunction and the reaction inputs, and build an error budget. Then test on a second reaction, and check whether the same inputs describe it. Report the cross sections and the widths separately.

## What counts

The target is met when at least 80% of held-out cross sections agree within 20%, the momentum widths agree within the stated uncertainty, and a run fits the time limit. Partial credit goes to correct momentum widths for one reaction, with the error budget documented.
