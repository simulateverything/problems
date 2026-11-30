---
id: low-temperature-peroxy-mechanisms
title: Low-temperature oxidation mechanisms for fuels with validated rule sets
short: Builds the chemical steps that govern how a fuel ignites at low temperature, a regime where the usual models often fail.
field: chemistry
tags:
- low-temperature-oxidation
- autoignition
- peroxy
- mechanism-generation
- combustion
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Engine modellers could predict knock and cool-flame behaviour for new fuels, which current models often miss.
target:
- metric: Mean absolute error in log10 of measured ignition delay at 650 to 900 K, held-out fuels
  goal: ≤ 0.3 log units
- metric: Fraction of measured low-temperature species (for example, hydroperoxides) that the mechanism reproduces within a factor of two, held-out fuels
  goal: ≥ 75%
- metric: Wall time to generate and validate a mechanism for a fuel of 10 heavy atoms, one 32-core CPU node
  goal: ≤ 3 days
compute: Mechanism generation for low-temperature chemistry explores many radical and peroxy steps. Validation needs many ignition simulations. Days on a CPU node is a realistic scale.
starting_points:
- name: RMG-Py
  url: https://github.com/ReactionMechanismGenerator/RMG-Py
  note: Open-source automatic mechanism generator that can build peroxy reaction networks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At low temperatures, a fuel ignites through a different set of steps than at high temperatures. Peroxy radicals and hydroperoxides form and break down in ways that set the timing of knock and cool flames. Many engine models use mechanisms that were tuned at high temperature, and they fail in this regime.

Writing the low-temperature steps by hand is slow. Automatic generation can produce them, but the rules for peroxy chemistry must be right, and the rates are uncertain.

The task is to build a generated low-temperature mechanism with validated rules, and to show that it predicts ignition delays and key species for held-out fuels.

## Why it matters

Engine developers working on knock and low-temperature combustion would use it on day one. Fuel developers would use it to compare candidate fuels for ignition behaviour before testing them in an engine.

## The benchmark

Status: **needed**.

Reference data are measured ignition delays from published rapid-compression and shock-tube experiments at low temperature, and measured hydroperoxide and other low-temperature species from published studies. The benchmark keepers hold out fuels not used in rule development. The harness reports the ignition error and the species recall on the stated CPU node.

## What exists today

Generated and hand-written low-temperature mechanisms exist for several fuels. They are used in research and show the main features of cool flames and knock, but errors are large for fuels outside those used in development, and the rules are seldom tested on held-out fuels.

## Where to start

Begin with a small alkane whose low-temperature ignition is well measured. Generate the peroxy network with a set of validated rules and compare the ignition delays with measurements. Then test on a second fuel held out from the rule development. Keep the rule set fixed, and report which steps have the largest effect on the low-temperature delay.

## What counts

Meets the target if the ignition and species lines both hold on held-out fuels within the stated time. Partial credit goes to a mechanism that reproduces the cool-flame behaviour for one fuel, with that fuel named.
