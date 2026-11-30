---
id: anharmonic-rates-reaction-families-open-tool
title: Open tool for consistent rate estimates across a reaction family
short: An open tool that gives rate estimates for a whole family of similar reactions from a few calculated ones, with checks against measured rates.
field: chemistry
tags:
- rate estimation
- reaction families
- linear free energy
- kinetics
- open source
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Kinetic models could cover many more reactions in a family without a full calculation for each, with checks that show where the estimate is weak.
target:
- metric: Mean absolute error in log10 rate constants at 300 and 1000 K for held-out reactions in the family, versus measured or converged calculated rates
  goal: ≤ 0.5 log10 units
- metric: Fraction of held-out reactions for which the tool flags its estimate as outside the reliable range, and that really are outside it
  goal: ≥ 80% of the unreliable cases flagged
- metric: Wall time for a family estimate of 50 reactions given the training set of calculated reactions, one 8-core CPU node
  goal: ≤ 15 min
compute: A few CPU-months to compute the training set of barriers for each family and test the tool. The tool itself is quick to run.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for setting up the calculated training reactions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A kinetic mechanism can contain thousands of reactions, but only a few have measured or calculated rates. Chemists fill the gaps with rate estimates from reaction families, where a reaction is assumed to behave like its closest relatives. These estimates are useful but often rest on old rules, and they can fail for reactions unlike the ones used to set them.

The problem is to build an open tool that estimates rate constants for a reaction family from a set of calculated or measured reactions, gives an error range for each estimate, and flags the estimates that fall outside the range where the family rule is reliable. The tool must be checked on held-out reactions that were not used to build the rules.

An open tool with honest flags would let modellers fill their mechanisms with estimates they can defend.

## Why it matters

Mechanism builders fill most of a large mechanism with estimates, and the weak ones decide the final prediction. On day one, a modeller could run the tool on a new family, see which estimates are flagged, and calculate only those barriers.

## The benchmark

Status: **needed**.

The training set is a set of reactions with calculated or measured rates, collected before the tool is frozen. A held-out set of reactions in the same families is chosen once by the benchmark keepers, along with reactions the tool should flag as outside the reliable range. The harness reports the rate errors, the flagging accuracy, and the run time on one 8-core node.

## What exists today

Rate estimation rules for reaction families are widely used in combustion and atmospheric modelling, and several open databases and estimators exist. The rules are often hand-built, and few tools report when an estimate is unreliable. Error ranges are rarely calibrated on held-out reactions.

## Where to start

Pick one reaction family with a set of calculated rates. Build a simple estimator from a few descriptors of the reactants and the barrier, and measure the held-out error. Add a reliability flag based on the distance to the training reactions. Test on held-out reactions, including some deliberately outside the family, and count how many unreliable estimates are flagged.

## What counts

A submission meets the target if held-out rate errors are at or below 0.5 log10 units, at least 80% of the unreliable estimates are flagged, and a 50-reaction family estimate takes 15 minutes or less on one 8-core node. Partial credit goes to an estimator that works for one family and to a flag that catches the out-of-family reactions.
