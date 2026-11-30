---
id: neural-uniform-electron-gas-2d
title: A neural wavefunction for the two-dimensional electron gas
short: A neural network that represents the ground state of a sheet of interacting electrons, a standard test case for many-electron theory.
field: quantum-matter
tags:
- electron gas
- neural quantum states
- two dimensions
- variational
- continuum
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: A reliable neural method for the electron gas would give benchmark energies for the many-electron methods used in materials theory.
target:
- metric: Ground-state energy per electron at intermediate density vs a converged diffusion Monte Carlo reference, absolute error
  goal: ≤ 1 mHa
- metric: Energy per electron at a second density, held out from training, vs the same reference, absolute error
  goal: ≤ 1 mHa
- metric: Wall time for one density point with 100 electrons, one H100 GPU
  goal: ≤ 24 h
compute: Variational optimisation with sampled electron configurations, each step costing many determinant evaluations. A GPU is needed for the larger electron numbers.
starting_points:
- name: NetKet
  url: https://www.netket.org
  note: Open library for neural quantum states and variational Monte Carlo, a base for continuum work.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The uniform electron gas is a simple model of electrons in a metal with a smooth background. It is the reference for many approximations in materials theory, so its ground-state energy at each density must be known accurately. Diffusion Monte Carlo has provided the reference values, but it needs a fixed-node approximation whose error is hard to control.

Neural wavefunctions have reached high accuracy for molecules and for some solids. For the electron gas, the wavefunction must respect exchange symmetry and the cusp conditions when electrons meet. Getting the energies accurate across densities, and not only at one, is the real test.

The task is a neural wavefunction for the two-dimensional electron gas, with energies checked against a converged reference at densities not used in training. It should report its energy error honestly at each density.

## Why it matters

Developers of density functionals and of many-electron methods use the electron gas energies as calibration. A neural benchmark would give a second, independent reference for those checks.

## The benchmark

Status: **needed**.

Reference data come from converged diffusion Monte Carlo energies for the two-dimensional electron gas at published densities, with their reported uncertainties. The benchmark uses densities chosen after the method is frozen, including one held out from training. The harness reports the energy per electron error at each density, and the wall time for one density point on one reference GPU.

## What exists today

Diffusion Monte Carlo gives the standard reference values, with a fixed-node error that is hard to remove. Neural wavefunctions have matched or nearly matched such references for molecules and some solids. For the homogeneous electron gas, neural methods have not yet been tested as widely across densities.

## Where to start

- Reproduce the energy of a small two-dimensional electron system with exact or converged references.
- Build the cusp and exchange constraints into the network, and check them.
- Train at one density, and test at a second density against the reference.
- Scale to 100 electrons and report the cost.

## What counts

Meeting the energy targets at both densities earns full credit. A method that matches the reference at one density with honest errors earns partial credit.
