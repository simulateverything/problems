---
id: fast-excited-states
title: Excited states you can trust, at TDDFT cost
short: Excitation energies and spectra as reliable as high-level coupled cluster, for the price of a time-dependent DFT calculation.
field: chemistry
tags: [excited states, TDDFT, EOM-CC, photochemistry, spectroscopy]
difficulty: 75
benchmark: needed
status: open
unlocks: Screening dyes, photocatalysts, OLED materials and photosensitive drugs with numbers you can act on.
target:
  - metric: Vertical excitation energies vs theoretical best estimates
    goal: MAE ≤ 0.10 eV
  - metric: Charge-transfer and Rydberg states
    goal: Maximum error ≤ 0.30 eV
  - metric: Cost for a 100-atom molecule, same basis and hardware
    goal: ≤ 3× a standard TDDFT calculation
compute: A few hundred GPU-hours for method development. The reference values largely exist already.
starting_points:
  - name: QUEST database
    url: https://lcpq.github.io/QUESTDB_website/
    note: Hundreds of highly accurate vertical excitation energies. The natural core of the benchmark.
  - name: PySCF TDDFT and EOM-CC
    url: https://pyscf.org
    note: Open implementations of both ends of the cost spectrum.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

Whenever light does something to a molecule, whether it is absorbed by a solar cell, gives a dye its colour, or breaks a bond, the molecule goes into an excited state. Predicting the energy of those states tells you what colour something is and what light can do to it.

The cheap method everyone uses is time-dependent DFT. It is often good, sometimes badly wrong, and which one you get depends on choices that are hard to make in advance. It is known to fail on certain kinds of states, such as those where an electron jumps from one end of the molecule to the other. Accurate methods exist, but they cost orders of magnitude more.

This problem asks for a method with the reliability of the expensive ones and the cost of the cheap one. It can be new theory, a learned correction, or a clever approximation. The benchmark doesn't care how.

## The benchmark

Status: **needed**. Most of the reference data already exists in public databases of theoretical best estimates. The benchmark needs a held-out portion, a fixed set of molecules for the cost test, and a harness that runs both the submission and a reference TDDFT calculation on the same hardware.

## Where to start

- Δ-learning on top of TDDFT, trained on accurate excitation energies, with features that know about charge transfer.
- Cheaper coupled-cluster variants, such as similarity-transformed or pair-natural-orbital EOM, made fast on GPUs.
- Range-separated functionals with tuning that is cheap and automatic.

## What counts

A reproduced result meeting all three targets on the held-out set.
