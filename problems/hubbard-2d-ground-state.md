---
id: hubbard-2d-ground-state
title: The ground state of the doped 2D Hubbard model
short: Settle what the simplest model of high-temperature superconductors does at 1/8 doping, with variational energies lower than anyone's.
field: quantum-matter
tags: [Hubbard model, neural quantum states, DMRG, AFQMC, superconductivity]
difficulty: 90
benchmark: draft
status: open
unlocks: An answer to whether the Hubbard model alone explains cuprate superconductivity, and a proving ground for every many-body method.
target:
  - metric: Variational energy per site, U/t = 8, 1/8 hole doping, t′ = 0 and t′ = −0.2t, benchmark lattices
    goal: Lower than every published variational result
  - metric: Extrapolated energy vs a second, independent method
    goal: Agreement within 0.002t per site
  - metric: Ground-state order (stripes, d-wave, or both)
    goal: Same verdict from two independent methods
compute: Large. State-of-the-art results have used thousands of GPU-hours per parameter point.
starting_points:
  - name: NetKet
    url: https://www.netket.org
    note: Neural quantum states in JAX, with the variational Monte Carlo machinery ready.
  - name: ITensor
    url: https://itensor.org
    note: Tensor networks and DMRG, the reference method on cylinders.
  - name: Absence of superconductivity in the pure 2D Hubbard model
    url: https://journals.aps.org/prx/abstract/10.1103/PhysRevX.10.031016
    note: A multi-method study that shows how hard, and how close, the question is.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

The Hubbard model is about as simple as a model of interacting electrons can be: electrons hop between sites on a square grid and pay an energy cost when two sit on the same site. Physicists have suspected for almost forty years that it holds the secret of high-temperature superconductors.

Nobody can solve it exactly for big enough grids. The best methods, from tensor networks to quantum Monte Carlo to neural networks, find several states with almost identical energies: some superconducting, some with stripes of charge. Which one wins depends on tiny energy differences, and on details such as the hopping to next-nearest neighbours.

This problem asks for energies low and precise enough to settle it.

## The benchmark

Status: **draft**. This one has an unusually clean benchmark, because nature supplies one. For a variational method, a lower energy is a better wavefunction, always. The benchmark evaluates a submitted wavefunction's energy by its own Monte Carlo sampling with error bars, on fixed lattices and parameters, and compares to a maintained table of the best published values. The final check adds a few lattice sizes kept hidden until a submission is frozen. The order verdict needs two independent methods to agree.

## Where to start

- Neural quantum states have improved fast and scale well on GPUs.
- Hybrids, such as a tensor network or a neural backflow on top of a good mean-field state, often beat either alone.
- Width-8 cylinders are where tensor networks are strongest. Beating them there would be news on its own.

## What counts

Lower variational energies than any published, verified by the benchmark, earn points straight away. Settling the order with two independent methods meets the target.
