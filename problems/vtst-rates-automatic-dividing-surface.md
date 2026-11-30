---
id: vtst-rates-automatic-dividing-surface
title: Automatic variational transition-state theory rate constants
short: A method that places the bottleneck of a reaction automatically and computes its rate constant at the best location, without a chemist choosing it.
field: chemistry
tags:
- variational transition state theory
- rate constants
- dividing surface
- kinetics
- automation
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Rate constants for many reactions could be computed with variational accuracy in one automated run, which is currently a specialist task for each reaction.
target:
- metric: Mean absolute error in log10 of rate constants at 300 to 1500 K versus experimental or converged dynamical reference rates, held-out reactions
  goal: ≤ 0.3 log10 units
- metric: Fraction of held-out reactions for which the automated bottleneck search gives the same rate as an expert-placed dividing surface, within 0.1 log10 units
  goal: ≥ 90%
- metric: Wall time for one variational rate calculation for a 10-atom reaction, one 16-core CPU node, given a potential energy surface
  goal: ≤ 6 h
compute: A few CPU-months to build the automatic search and test it on reference sets. Each reaction needs hundreds of energy and gradient evaluations along the path.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with path and structure tools to drive the bottleneck search.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Transition state theory assumes that the rate is set at one surface that the reaction must cross. Variational transition state theory finds the best place for this surface, the bottleneck, by testing many positions along the reaction path. This gives more accurate rates than the standard form, especially for reactions with weak bonds or loose transition states.

The problem is to automate the bottleneck search, so that the dividing surface is placed correctly for a broad set of reactions without an expert choosing it. The method must give rate constants that agree with experimental or converged dynamical references on held-out reactions, across a wide temperature range.

An automatic method would bring variational accuracy to the many reactions that currently use the simpler, less accurate form.

## Why it matters

Kinetics groups building mechanisms for fuels and atmospheres need rate constants for many reactions with loose transition states. On day one, a group could compute rate constants for a set of reactions of a new species with variational accuracy and compare them with the estimates they currently use.

## The benchmark

Status: **needed**.

Reference rate constants come from experimental measurements and from converged dynamical calculations on published reactions, collected before the method is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of tuning. The harness reports the rate errors over the temperature range, checks the bottleneck placement against expert choices on that set, and times one calculation on one 16-core node.

## What exists today

Variational transition state theory is implemented in several specialist codes, and it gives accurate rates for reactions with loose transition states. The bottleneck is usually placed by an expert or by a scan, which takes many calculations. Automated placement exists for some reaction classes but is not common across families.

## Where to start

Start with a barrierless or loose transition state where the bottleneck placement is known, and implement a scan along the reaction coordinate to find the minimum of the variational rate. Add a rule that narrows the scan using the energy profile. Compare with expert placements on a training set, then test the rule on held-out reactions over the full temperature range.

## What counts

A submission meets the target if held-out rate errors are within 0.3 log10 units, at least 90% of bottleneck placements match expert choices within 0.1 log10 units, and a 10-atom calculation finishes in 6 hours on one 16-core node. Partial credit goes to an automatic placement for one reaction family and to a validated rate comparison on held-out reactions.
