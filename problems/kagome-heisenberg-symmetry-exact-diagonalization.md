---
id: kagome-heisenberg-symmetry-exact-diagonalization
title: A symmetry-resolved exact diagonalization code for kagome magnets
short: An exact diagonalization code that finds the lowest states of the kagome spin model sector by sector, using the lattice symmetries.
field: quantum-matter
tags:
- exact-diagonalization
- kagome-lattice
- frustrated-magnets
- symmetry
- spin-liquid
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could map the full low-energy spectrum of kagome models on clusters large enough to see candidate spin liquid signatures, with no approximation beyond finite size.
target:
- metric: Ground-state energy per site on a 36-site kagome cluster, against a converged reference from an independent exact code, absolute error
  goal: ≤ 10⁻⁶ J
- metric: Number of lowest levels in the correct symmetry sector on a 36-site cluster, against the reference spectrum
  goal: All 20 lowest levels match
- metric: Wall time for the lowest 20 levels on a 36-site cluster, one 32-core CPU node with 256 GB memory
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Tens of CPU-hours and a large memory node for the 36-site cluster. Smaller clusters run on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Kagome magnets are made of spins on corner-sharing triangles, and the geometry makes them hard to order. Many candidate spin liquids are proposed for this lattice, and the question is which of them the real material realises. Exact diagonalization gives the true spectrum of a finite cluster, with no approximation beyond size.

The Hilbert space grows exponentially with the number of spins. Symmetries of the cluster, such as translations, rotations and total spin, cut the space into sectors that can be treated separately. Setting this up correctly is the main work, and errors in sector labels are easy to make and hard to spot.

The task is to write a symmetry-resolved exact diagonalization code for the Heisenberg model on the kagome lattice. It should give the lowest levels in each sector, label them correctly, and match an independent reference on the 36-site cluster.

## Why it matters

Theorists searching for spin liquid signatures in kagome materials would use it on day one to get the low-energy spectrum, which they can compare with the spectrum predicted by candidate theories.

## The benchmark

Status: **needed**.

An independent exact code gives the reference spectrum on the 36-site cluster for the same Hamiltonian. The benchmark keepers choose held-out couplings, including a second-neighbour term, after the code is frozen, and the reference values come from the independent code. Reference hardware is one 32-core CPU node with 256 GB memory. The harness reports the energy errors, the level-labelling agreement and the run time.

## What exists today

Exact diagonalization of kagome clusters is done in several research codes, and clusters of 36 sites are routine for specialists. Symmetry-resolved spectra with reliable labels are harder to get, and results for second-neighbour couplings are less common. A documented open code with reference spectra is not standard.

## Where to start

Build the 12-site kagome cluster and check the ground-state energy against a known reference. Add translation and point-group symmetry, and check that the sector dimensions sum to the full space. Then move to the 36-site cluster, extract the lowest levels in each sector, and compare with the independent code on the held-out couplings.

## What counts

Meets the target if the energy, level-labelling and time lines hold on held-out couplings. Partial credit goes to a 12-site cluster that matches the reference spectrum and to a 36-site ground-state energy within the energy target.
