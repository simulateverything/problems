---
id: fermi-surface-emulator-multiband
title: An emulator for Fermi surfaces of multiband metals
short: A fast model that maps band parameters to the shape of a metal's Fermi surface, checked against direct calculation.
field: quantum-matter
tags:
- fermi surface
- multiband
- emulator
- band parameters
- metals
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Quantum oscillation and transport studies could check many parameter sets against a Fermi surface shape at almost no cost.
target:
- metric: Fermi surface radius at 64 angles vs direct diagonalization, held-out parameters, max relative error
  goal: ≤ 1 %
- metric: Enclosed area of each Fermi surface sheet, relative error, held-out parameters
  goal: ≤ 0.5 %
- metric: Time to predict 100,000 parameter sets, one 8-core laptop CPU
  goal: ≤ 5 min
compute: Direct diagonalization over a momentum grid to produce training data. The emulator itself is very cheap to run.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open tools for numerical work and simple regression models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Fermi surface is the boundary in momentum space between filled and empty electron states. Its shape controls quantum oscillations, transport and many instabilities. For a multiband metal, the surface depends on several band parameters, and finding it for a new parameter set means a full diagonalization on a grid.

A learned emulator could map the parameters directly to the surface, which would make parameter scans quick. The emulator must be tested on held-out parameters, and its error near the topology changes, where sheets appear or merge, must be stated clearly.

The task is an emulator for the Fermi surfaces of a two-band or three-band tight-binding model, checked against direct diagonalization on parameters not used in training.

## Why it matters

Those who fit quantum oscillation data, or who check transport models against measured Fermi surfaces, need the shape for many parameter sets. A fast emulator makes such fits practical.

## The benchmark

Status: **needed**.

Reference data come from direct diagonalization of the tight-binding models on a dense momentum grid. The benchmark uses 500 held-out parameter sets chosen after the emulator is frozen, including sets near topology changes. The harness reports the radius and area errors on the held-out sets, and the prediction time for 100,000 sets on one reference CPU.

## What exists today

Fermi surfaces are computed routinely by direct diagonalization, which is accurate but slow for scans. Learned models for band structure exist, but they are often tested on energies rather than on surface shapes, and errors near topology changes are rarely reported.

## Where to start

- Diagonalise a two-band model on a grid of parameters, and find the Fermi surface radius at a set of angles.
- Train a simple regression model on the radii, and test on held-out parameters.
- Add a three-band case, and test near a Lifshitz transition.
- Report the error near topology changes separately.

## What counts

Meeting the radius and area targets on the held-out sets earns full credit. An emulator that is accurate for a two-band model away from topology changes earns partial credit.
