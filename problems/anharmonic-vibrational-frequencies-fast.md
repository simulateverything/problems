---
id: anharmonic-vibrational-frequencies-fast
title: Anharmonic vibrational frequencies at a fraction of the usual cost
short: Calculates the vibrational frequencies of a molecule including the stretching and bending that a simple harmonic model misses, at much lower cost.
field: chemistry
tags:
- anharmonic
- vibrations
- frequencies
- infrared
- quantum-chemistry
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Spectroscopists could assign measured bands to specific vibrations for medium-sized molecules, without waiting days for a full anharmonic calculation.
target:
- metric: Mean absolute error of fundamental vibrational frequencies vs measured gas-phase values, held-out small molecules
  goal: ≤ 10 cm⁻¹
- metric: Wall time for all frequencies of a 30-atom molecule, one 32-core CPU node
  goal: ≤ 2 hours
- metric: 'Pass/fail: method runs from an optimised structure with no per-molecule tuning of scale factors'
  goal: 'Yes'
compute: A full anharmonic calculation needs third and fourth energy derivatives, which are expensive. The fast route uses a reduced set of them, plus a fitted model, and runs on a CPU node.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source code that gives the harmonic force constants a fast anharmonic method needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simple model of a molecule's vibrations treats each bond as a spring. Real bonds stretch and bend in a more complicated way, and the difference shows up in the measured frequencies. Full anharmonic calculations capture it but need derivatives of the energy that are costly to compute.

Without them, chemists rely on scale factors fitted to reference molecules, which often do not transfer.

The task is to build a method that gives anharmonic fundamental frequencies for medium-sized molecules at a fraction of full cost, with errors stated against measured gas-phase values on molecules held out from tuning.

## Why it matters

Spectroscopists and reaction chemists use vibrational assignments to identify species and to check structures. On day one they would assign bands of a measured spectrum to vibrations they can then discuss.

## The benchmark

Status: **needed**.

Reference data are measured gas-phase fundamental frequencies from the literature and public spectral databases, for small molecules. The benchmark keepers hold out molecules not used in tuning. Full anharmonic reference calculations on a small subset provide an additional check. The harness reports frequency error and the run time on the stated CPU node.

## What exists today

Full second-order anharmonic methods are available in some open codes. They are accurate for small molecules, but their cost grows steeply with size. Harmonic calculations with scale factors are cheap and common, but the factors are fitted and do not always transfer to new molecule classes.

## Where to start

Start with small molecules that have well-measured fundamentals, such as water, formaldehyde and a few small alcohols. Compare a full anharmonic run with a reduced method on each, to learn how much accuracy the shortcut loses. Then test on a set of molecules left out of the tuning. Keep the derivative step sizes fixed and report the sensitivity to them.

## What counts

Meets the target if the frequency and timing lines both hold on held-out molecules, and the run has no per-molecule tuning. Partial credit goes to a method that meets the error line for small molecules only, stated clearly.
