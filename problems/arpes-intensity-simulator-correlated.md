---
id: arpes-intensity-simulator-correlated
title: An ARPES intensity simulator for correlated bands
short: A simulator that predicts what an ARPES experiment would measure for a correlated band structure, including matrix element and resolution effects.
field: quantum-matter
tags:
- arpes
- photoemission
- spectral function
- matrix elements
- correlated bands
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could simulate their own ARPES maps from a band model before measurement, and see which features are visible.
target:
- metric: Intensity map vs a reference calculation of the same spectral function, same matrix element model, relative error
  goal: ≤ 2 %
- metric: Wall time for a full ARPES map of 500 × 500 pixels, one 8-core laptop CPU
  goal: ≤ 1 min
- metric: Position of a band in the simulated map vs the input band, after resolution broadening, absolute error
  goal: ≤ 5 meV
compute: Evaluation of a spectral function over a momentum and energy grid, convolved with the instrument resolution. A laptop is enough.
starting_points:
- name: Wannier90
  url: https://wannier.org
  note: Source of tight-binding band models that can feed the simulator.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In angle-resolved photoemission, or ARPES, light knocks electrons out of a crystal, and their energy and angle are measured. The map that results shows the electron bands. In correlated materials, the bands are broadened and shifted, and the intensity depends on the light polarisation and the photon energy through matrix elements.

Simulating what the detector sees needs the spectral function, the matrix elements and the instrument resolution. Many interpretations skip one or more of these, and then a visible feature may be wrongly assigned to the band structure.

The task is a simulator that takes a band model or a spectral function, adds the matrix element and resolution, and returns the simulated ARPES map. It should reproduce a reference calculation and show the known effects of polarisation and broadening.

## Why it matters

Teams that run ARPES experiments need to know which features will show up, and which are artefacts of the geometry. A simulator lets them check a band interpretation before and after a measurement.

## The benchmark

Status: **needed**.

Reference data come from a reference calculation of the same spectral function and matrix element model, computed with a converged method. The benchmark uses band models and beamline settings fixed after the simulator is frozen, and a second set of settings held back for the final check. The harness reports the intensity error, the band position error after broadening, and the run time for a map on one reference laptop.

## What exists today

Simulators for ARPES intensities exist and are used by some groups, for simple band models. Full matrix element treatments and correlated spectral functions are less commonly combined in one tool. Comparison across tools with a common test is uncommon.

## Where to start

- Simulate the map for a simple two-band model with no matrix element, and check the band positions.
- Add a simple matrix element and polarisation dependence, and check the intensity against a reference.
- Add instrument resolution, and measure the band position error.
- Apply the simulator to a correlated spectral function.

## What counts

Meeting the intensity and position targets on the held-out settings earns full credit. A simulator that reproduces band positions for a simple model earns partial credit.
