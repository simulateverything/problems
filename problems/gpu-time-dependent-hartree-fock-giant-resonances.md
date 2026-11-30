---
id: gpu-time-dependent-hartree-fock-giant-resonances
title: GPU time-dependent Hartree-Fock for giant resonances
short: A GPU code that follows how a nucleus vibrates in time after a kick, to predict its giant resonances from the functional.
field: nuclear
tags:
- time-dependent-hartree-fock
- giant-resonances
- gpu
- density-functional
- collective-motion
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Giant resonance energies and widths for many nuclei could be predicted from the functional, which tests the functional against a wide set of data.
target:
- metric: Centroid energy of the isoscalar giant quadrupole resonance vs. measured values, nuclei with A = 16 to 208
  goal: ≤ 0.5 MeV mean error
- metric: Wall time for a 208-nucleon response run, one H100 GPU
  goal: ≤ 12 hours
- metric: Sum-rule check of the strength function vs. the exact energy-weighted sum rule, all test nuclei
  goal: ≤ 2%
compute: Time stepping of the mean-field equations on a three-dimensional grid for many steps. Needs a GPU node, a functional, and a grid code.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Giant resonances are collective vibrations of the whole nucleus, in which protons and neutrons move together. Their energies and widths tell us about the functional and about the nuclear matter it describes. Time-dependent Hartree-Fock follows the mean-field equations in time after a small kick, and extracts the response from the motion. The method is costly on a three-dimensional grid, and most codes have been run for a few nuclei only. The problem asks for a GPU code that computes giant resonance strengths for a wide range of nuclei, keeps the sum rules, and matches measured centroid energies within the stated error.

## Why it matters

Nuclear theorists testing functionals use the resonance energies to choose between candidate functionals. On day one, a user runs the code on one nucleus and compares the predicted centroid with measured values.

## The benchmark

Status: **needed**.

Reference data are measured giant quadrupole and monopole resonance centroids for nuclei with mass numbers 16 to 208, and exact sum rules. The benchmark fixes the functional and the grid before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports centroid errors, sum-rule violations, and wall time on one H100 GPU.

## What exists today

Time-dependent Hartree-Fock calculations have reproduced the centroid energies of giant resonances in many medium and heavy nuclei, and they are an established tool. Their cost on a grid is high, and many published runs cover only a few nuclei. Open GPU codes for the full response exist for some setups, but a standard, tested code for a wide range of nuclei is still lacking.

## Where to start

Start with a light doubly magic nucleus, and compute the quadrupole response after a small boost. Check the sum rules and the convergence with grid spacing. Port the time stepping to the GPU, and check that the results match the CPU version. Then move to heavier nuclei, timing each step. Compare the centroid energies with the measured values, and document the choice of kick strength and time step.

## What counts

The target is met when the centroid errors are within 0.5 MeV on average, the lead-208 run fits the time limit on one H100, and the sum rules hold within 2%. Partial credit goes to correct results for light doubly magic nuclei, or to a GPU speed-up that matches the CPU code.
