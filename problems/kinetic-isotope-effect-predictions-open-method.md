---
id: kinetic-isotope-effect-predictions-open-method
title: Predicting kinetic isotope effects for new reactions
short: A method that predicts how much swapping an atom for a heavier isotope changes a reaction rate, for reactions that have not been measured.
field: chemistry
tags:
- kinetic isotope effect
- rate constants
- isotopes
- tunnelling
- kinetics
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could predict isotope effects before running an isotope-labelled experiment, so that labelling studies are targeted at the steps that matter.
target:
- metric: Mean absolute error in log10 of the kinetic isotope effect at 300 K versus experimental values, for held-out reactions with deuterium or carbon-13 substitution
  goal: ≤ 0.15 log10 units
- metric: Fraction of held-out reactions whose isotope effect direction (normal or inverse) is predicted correctly
  goal: ≥ 95%
- metric: Wall time for one isotope effect prediction for a 12-atom reaction, one 8-core CPU node, given the potential energy surface
  goal: ≤ 30 min
compute: A few CPU-months to build the method and check it on experimental isotope data. Each reaction needs frequency calculations for each isotopologue.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with vibrational and isotope mass tools for building the isotopologue inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Replacing an atom with a heavier isotope, such as hydrogen with deuterium, changes the vibrational frequencies of a molecule and so changes the rate of reactions that break the bond. This kinetic isotope effect is a sensitive probe of the transition state, and it depends on tunnelling and on the shape of the barrier. Predicting it reliably needs the rate for each isotopologue to be computed consistently.

The problem is to build a method that predicts kinetic isotope effects for new reactions from a potential energy surface, giving values within about 0.15 log10 units of experiment on held-out reactions, and the correct direction in nearly all cases. The method must treat the tunnelling correction consistently for each isotope.

A good prediction would let chemists plan labelling experiments around the steps that the data can really test.

## Why it matters

Mechanistic chemists use isotope labelling to test which bond breaks in a reaction. On day one, a team could predict the isotope effect for two candidate rate-limiting steps and design a deuterium experiment that distinguishes them.

## The benchmark

Status: **needed**.

Reference isotope effects come from published experimental measurements on a set of reactions, collected before the method is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of tuning. The harness reports the isotope effect errors and direction accuracy on that set, and times one prediction on one 8-core node.

## What exists today

Isotope effects are often predicted with a simple harmonic model and a one-dimensional tunnelling correction. These give reasonable results for simple hydrogen transfers and larger errors for heavier atoms or for complex barriers. Multidimensional treatments are more accurate but rarely applied across many reactions.

## Where to start

Start with a set of hydrogen and deuterium transfer reactions with measured isotope effects. Compute the rates for each isotopologue with a harmonic model and a simple tunnelling correction, and measure the error. Add a more detailed tunnelling treatment and compare. Use the held-out set only after the treatment is fixed, and check the direction of each effect.

## What counts

A submission meets the target if held-out isotope effect errors are at or below 0.15 log10 units, at least 95% of directions are correct, and one prediction takes 30 minutes or less on one 8-core node. Partial credit goes to a method that works for hydrogen and deuterium transfers and to a validated direction check on a held-out set.
