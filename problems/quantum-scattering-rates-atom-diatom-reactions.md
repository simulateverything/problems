---
id: quantum-scattering-rates-atom-diatom-reactions
title: Quantum scattering rate constants for atom-diatom reactions
short: A quantum dynamics method that computes reaction rates for small gas-phase reactions from first principles, state by state.
field: chemistry
tags:
- quantum scattering
- reaction dynamics
- atom diatom
- rate constants
- gas phase
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Rate constants for small gas-phase reactions could be computed from the potential energy surface alone, including quantum effects that simpler theories miss.
target:
- metric: Mean absolute error in log10 of thermal rate constants between 200 and 1000 K versus experimental or converged reference rates, held-out atom-diatom reactions
  goal: ≤ 0.2 log10 units
- metric: Agreement of state-resolved reaction probabilities with converged reference calculations, held-out reactions, measured as mean absolute difference in probability
  goal: ≤ 0.02
- metric: Wall time for the thermal rate of one three-atom reaction over the temperature range, one 32-core CPU node, given the potential energy surface
  goal: ≤ 24 h
compute: Several CPU-months to build and test the code. Converged state-resolved calculations for each energy are costly, and many energies are needed.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for potential energy surface handling and structures that the dynamics code can read.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open quantum code for generating accurate points on the potential energy surface.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

For the simplest gas-phase reactions, such as an atom colliding with a diatomic molecule, the full quantum dynamics can be solved on a given potential energy surface. The result is a set of reaction probabilities for each state, which can be summed into thermal rate constants. These are the most accurate rates available, and they show quantum effects that approximate theories miss.

The problem is to build a quantum scattering code for three-atom reactions that computes state-resolved probabilities and thermal rate constants, and matches converged reference calculations on held-out reactions over a wide energy range. The code must run within a day on one node for the thermal rate of a single reaction.

A fast and reliable code would let combustion and atmospheric groups check the rate constants for their simplest elementary steps from first principles.

## Why it matters

Atmospheric and combustion theorists use exact dynamics to test simpler rate theories. On day one, a theorist could compute the thermal rate for a key elementary step on a new surface and use it as the reference for a cheaper approximate method.

## The benchmark

Status: **needed**.

Reference probabilities and rates come from converged quantum scattering calculations and experimental measurements on published atom-diatom reactions, collected before the code is frozen. A held-out set of reactions is chosen once by the benchmark keepers. The harness compares the state-resolved probabilities and thermal rates on that set, and times one thermal rate on one 32-core CPU node.

## What exists today

Quantum scattering codes exist for a small number of three-atom reactions and are used as benchmarks for approximate theories. They are tailored to specific systems and need expert setup. Converged results are available only for a limited set of surfaces, so validation outside that set is scarce.

## Where to start

Start with a three-atom reaction that has published converged probabilities and build a quantum scattering code on a hyperspherical or similar coordinate system. Match the reaction probabilities at a few energies, then compute the thermal rate and compare. Extend to a second reaction with a different barrier, and check convergence in the basis and the grid before the held-out test.

## What counts

A submission meets the target if held-out thermal rates are within 0.2 log10 units, state-resolved probabilities agree within 0.02 on average, and a thermal rate takes 24 hours or less on one 32-core node. Partial credit goes to probabilities that match one published reaction and to a convergence study on a held-out surface.
