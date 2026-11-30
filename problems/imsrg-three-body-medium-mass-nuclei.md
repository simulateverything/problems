---
id: imsrg-three-body-medium-mass-nuclei
title: IMSRG solver for medium-mass nuclei with three-body terms
short: A solver that gradually simplifies the nuclear Hamiltonian, so the energies of medium-mass nuclei can be read off with less work.
field: nuclear
tags:
- imsrg
- similarity-renormalization
- three-body-forces
- ab-initio
- medium-mass-nuclei
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Labs could compute energies and some excited states for medium-mass nuclei from the forces, including nuclei that other ab initio methods do not reach reliably.
target:
- metric: Ground-state energy vs. converged coupled-cluster reference, nuclei with A = 16 to 40, same interaction
  goal: ≤ 1 MeV
- metric: Wall time for an A = 40 IMSRG(3) flow, one 64-core CPU node with one GPU
  goal: ≤ 12 hours
- metric: Spread of ground-state energy across flow cutoffs, nuclei with A = 16 to 40
  goal: ≤ 0.5 MeV
compute: Flow equations with many three-body matrix elements. Needs a large-memory node, a reference code, and interaction files.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The in-medium similarity renormalization group, or IMSRG, is a method that changes the nuclear Hamiltonian step by step until it is nearly diagonal. The energy of the nucleus can then be read off with simpler calculations. Keeping the three-body terms in the flow is the costly step, and it limits how large a nucleus can be studied. Approximate schemes cut that cost but add errors that are hard to size. The problem asks for a solver that carries the three-body terms through the flow for medium-mass nuclei, with controlled approximations and an error estimate that comes from the solver itself. It should reproduce converged references for lighter nuclei and run in a time a research group can afford.

## Why it matters

Nuclear theory groups use it to predict energies and spectra of medium-mass nuclei, and to test interactions against data. On day one, a user runs the flow for a chosen nucleus and compares the energy with a measured value or an existing calculation.

## The benchmark

Status: **needed**.

Reference energies come from converged coupled-cluster calculations for the same interactions and basis. The harness runs nuclei with mass numbers 16 to 40 using fixed interaction files, checks the dependence on the flow cutoff, and compares the energies with the reference. A held-out set of nuclei and interactions, chosen by the benchmark keepers after the solver is frozen, is used for the final score. The harness records wall time on one 64-core CPU node with one GPU.

## What exists today

Open IMSRG codes handle two-body and approximate three-body terms for medium-mass nuclei, and they agree well with converged references for many closed-shell cases. The full three-body treatment is much more expensive, so most calculations use truncations. Open-shell nuclei and excited states need extra care. The size of the truncation error is often estimated by comparing several cutoffs, not by a rigorous bound.

## Where to start

Begin with an open IMSRG code for a closed-shell nucleus, and reproduce published energies at the two-body level. Add the three-body terms in a truncated form, and check how the energy changes with the cutoff. Then move the most expensive contraction, the three-body update, to the GPU, and test that the result matches the CPU version. Use the reference coupled-cluster energies to set the error bars. Extend to open-shell cases once the closed-shell results hold.

## What counts

The target is met when energies for A = 16 to 40 are within 1 MeV of the coupled-cluster reference, the A = 40 run finishes within the time limit, and the cutoff spread is within 0.5 MeV. Partial credit goes to closed-shell results alone, or to a two-body solver that meets the accuracy goal for light nuclei.
