---
id: strong-coupling-holstein-qmc
title: Quantum Monte Carlo for the Holstein model at strong coupling
short: A Monte Carlo code for electrons coupled to lattice vibrations, which gives reliable results in the strong-coupling regime where simpler methods fail.
field: quantum-matter
tags:
- holstein-model
- electron-phonon
- quantum-monte-carlo
- strong-coupling
- lattice-vibrations
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could check how electron-phonon coupling reshapes electron behaviour in the strong-coupling regime, which is where many polaron and charge-density-wave effects appear.
target:
- metric: Ground-state energy per site of a one-dimensional Holstein chain at strong coupling, against exact diagonalization, relative error
  goal: ≤ 10⁻³
- metric: Charge-density-wave structure factor on a 12×12 lattice, against a converged reference, relative error
  goal: ≤ 3%
- metric: Wall time for one 12×12 run at the target temperature to 0.2% statistical error, one H100 GPU
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for a few days per parameter point. Strong coupling needs the most sweeps.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Holstein model describes electrons that couple to vibrations of the atoms in a lattice. Strong coupling makes each electron pull the lattice into a local distortion, which is a polaron. Such polarons can order into charge-density waves, and they matter for many materials with strong electron-phonon coupling.

Monte Carlo can treat the model in a sign-free regime, but the number of lattice variables grows with the cutoff in phonon energy. At strong coupling the sampling slows down, and the cutoff can bias the results.

The task is to write a Monte Carlo code for the Holstein model that reaches the strong-coupling regime on 12×12 lattices, with a documented control of the phonon cutoff. It must match exact results on small chains and give converged structure factors on the larger lattice.

## Why it matters

Theorists studying polarons and charge order in electron-phonon systems would use it on day one to get reference results for strong coupling, where approximate theories are not reliable.

## The benchmark

Status: **needed**.

Exact diagonalization on one-dimensional Holstein chains with small phonon cutoffs gives exact energies for the chain test. The 12×12 structure factor is compared with a converged reference from an independent code at the same couplings, and the benchmark keepers choose held-out couplings and cutoffs after the code is frozen. Reference hardware is one H100 GPU. The harness reports the energy error, the structure factor error and the run time.

## What exists today

Quantum Monte Carlo for the Holstein model is used in research codes, mostly at weak and moderate coupling. Strong coupling needs many more sweeps and careful cutoff control. Results are often reported for one cutoff without a convergence study, and open codes with documented convergence are limited.

## Where to start

Check the one-dimensional chain energy against exact diagonalization at a small phonon cutoff. Add the phonon cutoff convergence test and find the cutoff at which the energy stops changing. Move to the 12×12 lattice at moderate coupling, compare the structure factor with the reference, then run the held-out strong-coupling points.

## What counts

Meets the target if the energy, structure factor and time lines hold on held-out couplings. Partial credit goes to exact agreement on a one-dimensional chain and to a converged structure factor within 5% at one coupling.
