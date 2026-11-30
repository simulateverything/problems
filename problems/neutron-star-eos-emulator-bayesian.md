---
id: neutron-star-eos-emulator-bayesian
title: A Bayesian emulator for neutron star matter equations of state
short: A fast stand-in for slow dense-matter calculations that lets researchers test many equations of state against neutron star observations.
field: nuclear
tags:
- neutron-stars
- equation-of-state
- emulator
- bayesian
- dense-matter
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Neutron star researchers could check any proposed dense-matter model against all current observations in minutes, and see at once which models survive.
target:
- metric: Emulator error on pressure vs density, mean relative error against the full calculation on 500 fresh parameter sets
  goal: ≤ 1 %
- metric: 'Posterior coverage: fraction of held-out neutron star mass-radius measurements inside the 90 % credible region'
  goal: ≥ 85 % and ≤ 95 %
- metric: Wall time for one full Bayesian inference on the emulator, one 8-core CPU node
  goal: ≤ 2 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Thousands of full dense-matter calculations to train the emulator, then Markov chain Monte Carlo runs over the emulator, which are cheap. A GPU helps for training.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The pressure of cold, dense matter sets how big a neutron star is for each mass. Observations of neutron star masses, radii and tidal effects from a merger can rule out many models. Each dense-matter model is slow to compute, so only a few can be tested by hand. An emulator learns the mapping from model parameters to observables from a set of examples, and then answers quickly for new parameters. The ask is an open emulator, with a clear error budget and a Bayesian inference workflow on top. It must reproduce the full calculation on fresh parameters, and it must give correct coverage of the observations held back for testing.

## Why it matters

Neutron star theorists and observers need to test dense-matter models against each new measurement. On day one, a user loads a proposed model, runs the inference, and gets its posterior probability alongside the current observations.

## The benchmark

Status: **needed**.

Reference values come from the full dense-matter calculation on fresh parameter sets, generated after the emulator is frozen. A blind, held-out set of neutron star observations, including radius and tidal measurements from public catalogues and gravitational-wave data, is kept by benchmark keepers and not shown to the author. The harness scores emulator error and posterior coverage on that set, and times one inference on an 8-core CPU node.

## What exists today

Emulators for dense-matter equations of state appear in published Bayesian studies, and they make inference over many parameters practical. Their error is usually reported only for the training range, and each study uses its own set of observations. A shared, versioned emulator with coverage tests is not yet standard.

## Where to start

Choose a parameter set for one dense-matter model with about ten parameters. Generate a few hundred full calculations on a space-filling design. Train a Gaussian process emulator for the pressure as a function of density, and check its error on fresh parameters. Then run an inference with the public mass and radius data. Check coverage on a held-out subset of observations before adding any others.

## What counts

Meeting the target means passing all four lines on the blind observations. Partial credit goes to an emulator that meets the accuracy line on fresh parameters and gives correct coverage for one class of observations.
