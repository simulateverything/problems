---
id: subgrid-protostellar-outflow-prescription
title: Calibrated outflow prescription for protostars in galaxy-scale simulations
short: A rule for how much gas and momentum young stars push out into their surroundings, calibrated against detailed simulations and observed outflows.
field: astrophysics
tags:
- protostellar outflows
- feedback
- subgrid model
- star formation
- calibration
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy simulations could include outflow feedback from young stars with a calibrated rule, so that their star formation rates and gas content follow from the local physics.
target:
- metric: Outflow momentum per solar mass of stars formed versus observed outflows in a held-out set of regions, mean log10 error
  goal: ≤ 0.3 dex
- metric: Star formation rate of a galaxy-scale test versus a detailed feedback simulation, relative error
  goal: ≤ 20 %
- metric: Overhead added to a galaxy-scale run by the rule, one 64-core CPU node
  goal: ≤ 10 %
compute: Calibration needs detailed outflow simulations of protostars, each taking days, and a set of galaxy-scale tests that take a few GPU-days each.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Young stars launch jets and winds while they are still gaining mass. These outflows push gas out of the star-forming region and can stop further collapse. Their combined effect on the surrounding cloud is a form of feedback that helps set how efficiently the cloud forms stars.

Galaxy simulations cannot resolve the scale of a single outflow, so they must include its effect through a subgrid rule. The rule depends on how much mass a star gains and how it is launched, and both are uncertain. Calibrated rules exist, but they often rely on observed outflows that are biased toward the strongest cases.

The problem asks for a subgrid outflow rule that is calibrated against detailed simulations and observed outflows, and that gives the right star formation rate in a galaxy-scale test. It must be tested on regions that were not used for calibration.

## Why it matters

Galaxy modellers need outflow feedback from young stars to reproduce how star formation is regulated. Star-formation theorists use the same rule to test the physics of launching and its effect on cloud collapse.

## The benchmark

Status: **needed**.

Reference outflow momenta come from detailed protostellar outflow simulations and from published observations of outflows. A set of regions is held back by the benchmark keepers, chosen after the rule is frozen, and is not used for calibration. The galaxy-scale test compares the star formation rate with a detailed feedback simulation. The harness reports errors on each set and the overhead on the stated CPU node.

## What exists today

Galaxy simulations often include outflow feedback through simple rules with free parameters, tuned to match galaxy observations. Detailed protostellar simulations show how the outflow depends on the mass gain and the launch. Observed outflow momenta are used for calibration, but they are biased toward strong outflows, and few rules are tested on blind regions.

## Where to start

Run detailed protostellar outflow simulations over a range of accretion rate and stellar mass, and record the momentum each one delivers. Fit a rule that gives the momentum per unit mass formed, and calibrate it on part of the observed outflows. Test it on held-back regions and on a galaxy-scale test against a detailed feedback simulation. Report where the rule is least certain. Publish the rule and its tests.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a rule that meets the outflow line on one class of regions, and to a documented galaxy-scale comparison that shows the size of the star formation change.
