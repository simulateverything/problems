---
id: gpu-coupled-cluster-open-shell-nuclei
title: GPU coupled-cluster solver for open-shell nuclei
short: A fast, open solver that computes the energies of nuclei with partly filled shells, starting from the forces between nucleons.
field: nuclear
tags:
- ab-initio
- coupled-cluster
- gpu
- nuclear-structure
- open-shell
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Labs could predict the energies of many mid-mass nuclei that have never been measured, and check theory against new beam data within days.
target:
- metric: Ground-state energy vs. a converged reference code, nuclei with A = 16 to 56, same interaction and basis
  goal: ≤ 0.5 MeV
- metric: Wall time for a 56-nucleon open-shell calculation, one H100 GPU
  goal: ≤ 6 hours
- metric: 'Test: runs the open-shell benchmark set with reproducible output and no hand tuning per nucleus'
  goal: Pass
compute: Large tensor contractions that need a GPU node with plenty of memory. A reference code and published interaction files are needed for checks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Coupled-cluster theory is one of the few ways to compute the energy of a heavy atomic nucleus starting from the forces between its protons and neutrons. It builds the answer from a reference state and adds corrections that describe how the particles interact. For nuclei with a partly filled shell, the calculation needs extra terms, and the number of these terms grows fast with the size of the nucleus. Open codes handle these cases, but most of their time goes into large tensor contractions that were tuned for older processors. The problem asks for a solver for open-shell nuclei that runs these contractions on GPUs, includes the extra terms, and gives the same energies as a trusted reference code. Getting the right answer matters more than raw speed.

## Why it matters

Nuclear theory groups and experimental groups planning beam time use these energies to choose measurements and to check interactions. On day one, a user computes energies and excitation patterns for an isotope that has not been measured, and uses them to decide which experiment to run next.

## The benchmark

Status: **needed**.

Reference energies come from a converged calculation with an established code, using the same two-nucleon and three-nucleon interactions and the same basis. The benchmark uses open-shell nuclei with mass numbers 16 to 56, fixed before the solver is frozen. A held-out set of nuclei, picked by the benchmark keepers after the freeze, is used for the final score. The harness runs each case from a fixed input file, compares ground-state energies, and records wall time and peak memory on one H100 GPU node.

## What exists today

Several open coupled-cluster codes handle closed-shell nuclei well, and open-shell cases with more effort. Their main limit is cost: the largest runs need big CPU clusters, and heavier nuclei are slow. Few open codes use GPUs for the full set of terms, so the gain on a single node is still limited. Accuracy for mid-mass nuclei is good when the interaction is modern. The truncation of the basis and the three-nucleon terms still set error bars that users often estimate by hand.

## Where to start

Begin with an existing open coupled-cluster code for closed-shell nuclei, and check it against published energies for a few light cases. Next, move the most expensive tensor contractions to GPU libraries one at a time, and test each step against the CPU version. Add the open-shell equations last, starting with one extra nucleon, and check the energies against a higher-accuracy reference. Measure time and memory at each step, so you know which change earned its cost. Expect the hardest part to be the bookkeeping for the extra terms, not the GPU code itself.

## What counts

The target is met when the open-shell energies match the reference within 0.5 MeV, the run fits the time limit, and the reproducibility test passes. Partial credit goes to a correct solver for closed-shell nuclei, or to a GPU speed-up that matches CPU results, even if the open-shell cases are not finished.
