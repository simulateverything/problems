---
id: lattice-afqmc-hubbard-gpu
title: An auxiliary-field QMC code for Hubbard clusters on a GPU
short: An auxiliary-field quantum Monte Carlo code for Hubbard clusters that uses a trial state to limit the sign problem and runs on a GPU.
field: quantum-matter
tags:
- afqmc
- auxiliary-field
- hubbard-model
- sign-problem
- gpu
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could study Hubbard clusters away from half filling with a controlled sign-problem bias, where determinant methods stop working.
target:
- metric: Ground-state energy of a 4×4 Hubbard cluster at 1/8 filling, against exact diagonalization, relative error
  goal: ≤ 0.5%
- metric: Ground-state energy of an 8×8 Hubbard cluster at 1/8 filling, against a converged reference, relative error
  goal: ≤ 1%
- metric: Wall time for one 8×8 ground-state run to statistical error 0.1%, one H100 GPU
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for hours to a day per parameter point. Trial-state preparation adds a small cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Auxiliary-field quantum Monte Carlo finds a ground state by projecting a simple trial state onto the lowest energy. It is a useful tool for electrons away from half filling, where many methods struggle. The price is a bias that depends on the trial state, and a sign problem that appears when the sampling is not sign-free.

The usual fix is the constrained-path approximation, which removes the sign problem at the cost of a bias that is hard to control. Choosing the trial state and the constraint well decides whether the answer is useful.

The task is to build an auxiliary-field QMC code for Hubbard clusters at moderate filling, with a documented trial state and a controlled bias. It must match exact results on 4×4 clusters and give converged energies on 8×8 clusters within the stated targets.

## Why it matters

Theorists studying electrons on lattices away from half filling would use it on day one to get ground-state energies that tell them which states are competitive, before they commit to larger runs.

## The benchmark

Status: **needed**.

Exact diagonalization on a 4×4 cluster gives the exact ground-state energy. The 8×8 reference is a converged result from an independent QMC or DMRG-style code at the same filling, and the held-out fillings and interaction strengths are chosen by the benchmark keepers after the code is frozen. Reference hardware is one H100 GPU. The harness reports the energy errors and run time.

## What exists today

Auxiliary-field QMC is used for Hubbard-type models in research codes, and the constrained-path bias is well studied for small clusters. Results at moderate filling on 8×8 clusters are costly, and the bias is hard to remove completely. Open codes with documented trial-state choices are limited.

## Where to start

Implement the free-electron trial state and check the 4×4 energy at a single interaction strength against exact diagonalization. Add the constrained-path step and measure the bias as the trial state improves. Move to 8×8 and compare with the converged reference on the held-out fillings. Record the bias for each setting.

## What counts

Meets the target if the energy and time lines hold on held-out fillings and interaction strengths. Partial credit goes to an energy match on the 4×4 cluster and to an 8×8 result within 2% of the reference.
