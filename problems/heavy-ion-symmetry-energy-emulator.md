---
id: heavy-ion-symmetry-energy-emulator
title: An emulator of heavy-ion collision models for symmetry energy inference
short: A fast stand-in for slow transport simulations of heavy-ion collisions, used to infer how neutrons and protons differ in dense matter.
field: nuclear
tags:
- symmetry-energy
- heavy-ion
- transport
- emulator
- nuclear-matter
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Heavy-ion experiments and neutron star modellers could share one symmetry energy constraint, computed from the same transport model and data.
target:
- metric: Emulator error on the flow and yield observables vs the full transport model on 300 fresh parameter sets, mean relative error
  goal: ≤ 3 %
- metric: Recovered symmetry energy slope at saturation density vs a blind reference value set by benchmark keepers, absolute error
  goal: ≤ 15 MeV
- metric: Wall time for one parameter inference on the emulator, one 8-core CPU node
  goal: ≤ 4 h
- metric: Coverage of held-out experimental observables inside the 90 % credible region
  goal: ≥ 85 % and ≤ 95 %
compute: Hundreds of full transport simulations per model, each costly on a CPU cluster, plus cheap emulator inference. Full transport runs take many hours each.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heavy-ion collisions in the laboratory heat and compress nuclear matter for a short time. How neutrons and protons flow and mix in these collisions depends on the symmetry energy, which says how the energy of matter changes when neutrons replace protons. The same symmetry energy controls the size of neutron stars. Transport models that describe the collisions are slow and have many inputs. The ask is an emulator of these models, trained on runs over the parameter space, and an inference that uses real flow and yield data to constrain the symmetry energy. It must match the full model on fresh parameters and give honest coverage on held-out data.

## Why it matters

Heavy-ion and nuclear structure groups want a single constraint on the symmetry energy that they can share with neutron star modellers. On day one, a group feeds its flow data into the pipeline and gets a constraint on the slope of the symmetry energy with an uncertainty band.

## The benchmark

Status: **needed**.

Reference values come from full transport runs on fresh parameter sets generated after the emulator is frozen. Published flow and yield measurements from heavy-ion experiments are split into training and held-out sets, and benchmark keepers hold back a blind set of observables that the author never sees. The harness scores emulator error and coverage, and times one inference on an 8-core CPU node.

## What exists today

Emulator-based constraints on the symmetry energy have appeared in published studies, mostly for one transport model at a time. Results depend on the model's treatment of collisions, and the spread between models is often larger than the quoted uncertainties. A shared emulator and a common set of observables is not yet common.

## Where to start

Choose one transport model and one observable, such as the neutron-proton flow ratio. Run a space-filling design over the symmetry energy slope and two other key parameters. Train an emulator and test its error on fresh runs. Infer the slope from the measured observable, and check the coverage on a held-out observable. Only then add a second model.

## What counts

Meeting the target means passing all four lines on the blind observables. Partial credit goes to an emulator that reproduces the full model within 5 % on fresh parameters and gives a documented slope constraint for one observable.
