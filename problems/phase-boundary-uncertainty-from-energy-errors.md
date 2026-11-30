---
id: phase-boundary-uncertainty-from-energy-errors
title: Phase boundaries with confidence ranges from energy errors
short: A tool that states how sure a predicted phase boundary is, by propagating the uncertainty of the energies it was computed from.
field: materials
tags:
- uncertainty-quantification
- phase-diagrams
- calphad
- error-propagation
- alloys
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: A predicted phase diagram would come with honest error bars, so a designer could tell which boundaries to trust and which to measure before committing to an alloy.
target:
- metric: 'Coverage: share of 200 measured phase boundary points, across 20 binary systems, that fall inside the predicted 90 % confidence range'
  goal: ≥ 85 %
- metric: Width of the 90 % confidence range for liquidus temperatures, averaged over the same points, compared with the measured-model error
  goal: ≤ 60 K
- metric: Wall time to add uncertainty to one binary phase diagram, one 64-core CPU node, given an existing ensemble of models
  goal: ≤ 12 h
compute: An ensemble of 50 to 100 fitted or learned energy models per system, plus the cost of the diagram itself for each member. CPU-bound.
starting_points:
- name: pycalphad
  url: https://github.com/pycalphad/pycalphad
  note: Computes phase diagrams from thermodynamic models, which can be run once per ensemble member.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A phase diagram is only as accurate as the energies used to build it. Those energies carry errors from quantum methods and from fitted models, and a small error in the free energy of one phase can move a boundary by many degrees. Yet most published diagrams are shown as single lines, with no statement of how far the boundaries might be from the truth.

This problem asks for a tool that takes an ensemble of plausible thermodynamic models for a binary or ternary system, and turns it into phase boundaries with confidence ranges. The ranges should be calibrated, so that about 90 % of measured boundaries fall inside them, and they should be narrow enough to be useful for design.

The difficulty is building an ensemble that reflects the real error, not just the spread of one fitting method, and computing the ranges cheaply enough to use routinely.

## Why it matters

Alloy designers choosing compositions for heat treatment need to know whether a boundary is reliable enough to act on. On day one they would compute the ranges for a candidate system, and decide which boundary needs a measurement before a production run.

## The benchmark

Status: **needed**.

Measured phase boundary points for 20 binary systems from the literature are the external reference, with 10 systems held back by the benchmark keepers and revealed after the method is frozen. The ensemble is built from DFT energies with fixed settings and from the fitting method used in the benchmark. Coverage is checked on the 200 measured points. Reference hardware is one 64-core CPU node.

## What exists today

Parameter uncertainty is discussed for CALPHAD fits, and sensitivity analysis is used in some studies. Few published phase diagrams carry calibrated confidence ranges, and the errors of first-principles energies are rarely propagated into the boundaries. A benchmarked, calibrated method for phase boundary uncertainty is not yet standard practice.

## Where to start

Pick one binary system with a well-measured diagram. Build an ensemble of 20 models by fitting to bootstrap samples of the DFT data, and compute the boundaries for each. Measure the coverage against the measured points. Widen or narrow the ensemble with a simple scaling factor, and choose the factor on a validation set. Then add the energy-error model and repeat on the held-out systems.

## What counts

A solution meets the target if the coverage, range-width and timing goals hold on the held-out systems. Partial credit goes to a method that reaches the coverage goal on one binary system, with its range widths reported.
