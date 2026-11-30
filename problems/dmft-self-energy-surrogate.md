---
id: dmft-self-energy-surrogate
title: A surrogate that predicts DMFT self-energies across parameters
short: A trained model that predicts the self-energy of a correlated metal from its parameters, in place of a full DMFT solve.
field: quantum-matter
tags:
- dmft
- surrogate model
- self-energy
- emulator
- correlated electrons
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Phase diagram scans of correlated models could use the surrogate for a first pass, and send only the interesting points to full DMFT.
target:
- metric: Self-energy on the Matsubara axis vs full DMFT on held-out parameter points, relative error
  goal: ≤ 2 %
- metric: Predicted quasiparticle weight vs full DMFT on 50 held-out points, max absolute error
  goal: ≤ 0.01
- metric: Time to evaluate 10,000 parameter points, one H100 GPU
  goal: ≤ 1 min
compute: Training data from many full DMFT runs, which is the costly part. The surrogate itself is cheap to evaluate.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open toolkit for DMFT runs that generate the training and held-out data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dynamical mean-field theory gives the electron self-energy of a correlated metal, which shows how strongly the electrons interact. A full DMFT solve for one parameter point takes a long time, and a phase diagram needs many points. A scan over interaction, filling and temperature is therefore slow.

A surrogate model can learn the mapping from parameters to self-energy. Once trained on DMFT results, it gives the self-energy for a new point almost instantly. The risk is that it interpolates poorly in regions where the physics changes quickly, such as near a Mott transition.

The task is a surrogate for the self-energy of a single-band Hubbard model across interaction, filling and temperature. It must be checked on held-out points against full DMFT, with error reported most of all near phase boundaries.

## Why it matters

Groups who map phase diagrams of correlated models would use the surrogate to choose where to run full DMFT. A tested surrogate turns a slow scan into a fast first pass.

## The benchmark

Status: **needed**.

Reference data come from full DMFT runs on a single-band Hubbard model, with the self-energy on the Matsubara axis. The benchmark uses 50 held-out parameter points chosen after the surrogate is frozen, with a number of them placed near the Mott transition. The harness reports the self-energy error at each point, the quasiparticle weight error, and the evaluation time on one reference GPU.

## What exists today

Machine-learned surrogates for DMFT quantities have been explored, and some groups have used them to speed up scans. Their accuracy near phase boundaries is often reported only qualitatively. Public, held-out tests with a common protocol are scarce.

## Where to start

- Generate DMFT self-energies on a coarse parameter grid, and train a simple regression model.
- Test on held-out points away from the transition, and report the error.
- Add points near the Mott transition, and test the surrogate there.
- Freeze the model and run the final held-out check.

## What counts

Meeting the self-energy and quasiparticle targets on the held-out points earns full credit. A surrogate that is accurate away from the transition, with honest errors near it, earns partial credit.
