---
id: gpu-quantum-monte-carlo-light-nuclei
title: GPU quantum Monte Carlo for light nuclei up to carbon-12
short: A GPU code that uses quantum Monte Carlo sampling to compute the energies of light nuclei, up to carbon-12, from the forces.
field: nuclear
tags:
- quantum-monte-carlo
- gpu
- light-nuclei
- ab-initio
- wavefunction
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Benchmark energies and wavefunctions for light nuclei would be cheap to produce, and could be used to test faster methods and train emulators.
target:
- metric: Mean absolute error of ground-state energy vs. experiment, nuclei with A = 4 to 12, same interaction
  goal: ≤ 0.5 MeV
- metric: Time to 0.1 MeV statistical error for carbon-12, one H100 GPU
  goal: ≤ 48 hours
- metric: Agreement with a reference code on the helium-4 and lithium-6 test cases, same interaction
  goal: ≤ 0.1 MeV
compute: Many Monte Carlo walkers on a GPU, for many hours per nucleus. Needs trial wavefunctions and interaction files.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Quantum Monte Carlo methods use random sampling to solve the Schrödinger equation for a few nucleons. They are among the most accurate ways to compute light nuclei from interactions, and they give wavefunctions that other methods can use. Their cost grows quickly with the number of nucleons, and the sign problem adds noise for some interactions. Existing codes often run on large clusters and need carefully built trial wavefunctions for each nucleus. The problem asks for a GPU code that handles nuclei up to carbon-12, reaches the target statistical error within a day or two on one GPU, and matches experiment and reference codes on the test cases. It should also export wavefunctions that other solvers can read.

## Why it matters

Theorists and experimentalists who need accurate light-nucleus benchmarks would use it to check cheaper methods and to plan measurements with light nuclei. On day one, a user runs the code on a chosen light nucleus and compares the energy with the table.

## The benchmark

Status: **needed**.

Reference values are measured energies for the light nuclei, plus results from an established quantum Monte Carlo code for helium-4 and lithium-6 with the same interaction. A set of nuclei and interactions is fixed before the freeze. A held-out set, chosen by the benchmark keepers after the freeze, is used for the final score. The harness runs each case on one H100 GPU, records the statistical error, and compares energies and timings against the references.

## What exists today

Quantum Monte Carlo codes have reproduced energies of light nuclei through carbon-12 with modern interactions, and they are among the most accurate ab initio results. Their cost is high, and the codes are often run on large CPU clusters with hand-built trial wavefunctions. Some GPU work exists, but few open codes cover the full range of nuclei and interactions. Results for heavier nuclei remain out of reach for this class of method.

## Where to start

Begin with a helium-4 calculation using a simple trial wavefunction, and compare with a published value to confirm the setup. Port the walker update to the GPU, and check that the statistics match the CPU version. Improve the trial wavefunction with a few parameters fitted on small runs. Then add lithium-6, and then carbon-12, watching the cost and the sign behavior at each step. Export the final wavefunctions in a documented format.

## What counts

The target is met when the mean absolute error for A = 4 to 12 is within 0.5 MeV, the carbon-12 run reaches 0.1 MeV in 48 hours on one H100, and the reference checks pass. Partial credit goes to a correct helium-4 and lithium-6 code, or to a GPU speed-up that matches the reference energies.
