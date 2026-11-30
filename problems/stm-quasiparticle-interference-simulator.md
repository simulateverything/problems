---
id: stm-quasiparticle-interference-simulator
title: A quasiparticle interference simulator for STM maps
short: A simulator that predicts the ripple patterns in STM maps caused by electron scattering, so they can be read back into the band structure.
field: quantum-matter
tags:
- quasiparticle interference
- stm
- fourier transform
- scattering
- fermi surface
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could match measured interference patterns to a band and scattering model, and identify which scattering vectors are real.
target:
- metric: Scattering vectors and their intensities vs a reference calculation for a two-band model with disorder, relative error
  goal: ≤ 5 %
- metric: Position of scattering features in the simulated map vs input Fermi surface, absolute error in momentum
  goal: ≤ 1 % of the Brillouin zone
- metric: Wall time for a 256 × 256 simulated map with 1,000 energies, one H100 GPU
  goal: ≤ 1 h
compute: Many local spectral calculations, followed by a two-dimensional Fourier transform at each energy. A GPU helps for dense maps.
starting_points:
- name: Wannier90
  url: https://wannier.org
  note: Source of realistic band models for the simulator's input.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an STM tip scans a metal, electrons scatter off impurities and defects, and the scattered waves interfere. The interference creates ripples in the local density of states. Fourier transforming the map gives peaks at the scattering vectors, which connect points on the Fermi surface.

Predicting these patterns requires a model of the band structure, the scattering matrix elements and the impurity distribution, all at many energies. Simple models give the main peaks, but the matrix elements can suppress or enhance some of them, and that makes the reading of data ambiguous.

The task is a simulator that takes a band model and a disorder model, and predicts the quasiparticle interference map and its Fourier transform. It should reproduce a reference calculation and should show how the matrix elements change the patterns.

## Why it matters

Surface and materials scientists use interference maps to map the Fermi surface and to check theories of electronic order. A simulator gives them the patterns to compare with measured maps.

## The benchmark

Status: **needed**.

Reference data come from a reference calculation of the same two-band model with disorder, computed with a converged method. The benchmark uses band models and disorder settings fixed after the simulator is frozen, and a second model held back for the final check. The harness reports the scattering vector intensity error, the momentum error of the features, and the map time on one reference GPU.

## What exists today

Interference simulators exist for simple band models and standard matrix element approximations. Results for correlated or multi-orbital surfaces are less tested, and the treatment of matrix elements varies between groups.

## Where to start

- Simulate the interference map for a single-band model with random impurities, and check the main scattering vector.
- Add a matrix element, and see how it changes the intensities.
- Extend to a two-band model, and compare with the reference.
- Run the dense map and report the time.

## What counts

Meeting the intensity and momentum targets on the held-out model earns full credit. A simulator that gives the main scattering vectors correctly for a single-band model earns partial credit.
