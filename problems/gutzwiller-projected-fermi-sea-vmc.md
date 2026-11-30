---
id: gutzwiller-projected-fermi-sea-vmc
title: A variational Monte Carlo code for projected Fermi-sea spin liquids
short: A variational Monte Carlo code for spin liquid candidate states built from projected electrons, checked against exact energies on small clusters.
field: quantum-matter
tags:
- variational-monte-carlo
- gutzwiller-projection
- spin-liquid
- fermi-sea
- frustrated-magnets
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could rank many candidate spin liquid states by energy on lattices much larger than exact diagonalization can handle.
target:
- metric: Variational energy per site of the best candidate on a 24-site triangular cluster, against exact diagonalization, relative error
  goal: ≤ 2%
- metric: Ranking of 10 candidate states by energy, against exact-diagonalization ranking on 24 sites, fraction of pairs in the correct order
  goal: ≥ 95%
- metric: Wall time for one energy optimisation on a 144-site cluster, one 32-core CPU node
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Hours per candidate state on one CPU node. Optimisation of many parameters is the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spin liquid can be described by starting from a Fermi sea of electrons and projecting out the states with two electrons on a site. This Gutzwiller projection gives a family of trial wavefunctions, each with its own pattern of fluxes and pairings. Variational Monte Carlo then estimates the energy of each trial state for large lattices.

The result is only as good as the trial family, and the energy is an upper bound that can be far above the true ground state. Choices such as the flux pattern and the variational parameters change the ranking, and optimisation can stall in local minima.

The task is to write a variational Monte Carlo code that takes a projected Fermi-sea trial state, optimises its parameters, and returns an energy that can be ranked against other candidates. It must reproduce exact rankings on 24-site clusters.

## Why it matters

Theorists comparing spin liquid proposals for a frustrated magnet would use it on day one to see which trial state has the lowest energy on a lattice too large for exact diagonalization.

## The benchmark

Status: **needed**.

Exact diagonalization on a 24-site triangular cluster gives the reference energies and ranking. The 144-site timing runs use held-out candidate states chosen by the benchmark keepers after the code is frozen, and their reference energies come from a converged DMRG or another independent variational code. Reference hardware is one 32-core CPU node. The harness reports the energy error, the ranking accuracy and the run time.

## What exists today

Projected Fermi-sea variational states have been used for triangular and kagome models in the literature, and they give useful energies. Parameter optimisation is sensitive to starting points, and comparisons between papers use different optimisers. Open codes with documented ranking accuracy are limited.

## Where to start

Build one projected trial state on a 12-site triangular cluster and check its energy against exact diagonalization. Add the parameter optimisation with several random starts and check that they reach the same minimum. Extend to 24 sites, and compare the ranking of a set of candidates with the exact one. Then run the held-out candidates on 144 sites.

## What counts

Meets the target if the energy, ranking and time lines hold on the held-out candidates. Partial credit goes to a correct ranking of candidates on 12 sites and to a 24-site energy within 3% of exact diagonalization.
