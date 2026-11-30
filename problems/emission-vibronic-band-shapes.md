---
id: emission-vibronic-band-shapes
title: Fast fluorescence spectra with full vibronic band shapes
short: Predicts the full shape of a dye's glow, not just its peak, using a fast model of how the molecule vibrates when it emits light.
field: chemistry
tags:
- fluorescence
- vibronic
- franck-condon
- emission
- spectra
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Dye and sensor designers could compare a predicted glow spectrum with a lab measurement before they make a compound, including the shape of the peak.
target:
- metric: Mean absolute error of the emission peak position vs measured fluorescence maxima, held-out dyes
  goal: ≤ 0.1 eV
- metric: Hellinger distance between predicted and measured emission band shapes, held-out dyes
  goal: ≤ 0.1
- metric: Wall time for one emission spectrum of a 60-atom dye, one 16-core CPU node
  goal: ≤ 1 hour
compute: One spectrum needs excited-state and ground-state geometry optimisations and vibrational frequencies. That is roughly the cost of a few DFT geometry optimisations and frequency calculations.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source code that can compute the geometries and frequencies needed as inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a dye glows, it emits light at many slightly different energies. Those energies come from the molecule vibrating in many ways as it falls back to the ground state. The spread of these energies gives the shape of the emission band, and the shape matters for colour purity and for sensors.

A standard way to predict the shape adds up overlaps between vibrational states. That sum becomes expensive for flexible molecules with many vibrations, and the simple harmonic picture used by most codes fails for large twisting motions.

The task is to build a fast, open code that predicts both the peak position and the band shape for dyes, and to show it matches measurements on molecules it was not tuned on.

## Why it matters

Dye chemists and sensor developers would use it on day one to rank candidate molecules by the colour and width of their glow. A narrow, well-placed band is often what makes a material useful, and a shape prediction saves a synthesis round when it is wrong.

## The benchmark

Status: **needed**.

Reference data are measured fluorescence spectra and peak maxima from published work and public spectral databases, for dyes not used in tuning. The benchmark keepers hold out a set of dyes with different scaffolds. Speed is measured on the stated CPU node. Shapes are compared with measured band shapes after the same normalisation.

## What exists today

Open codes can compute Franck-Condon emission spectra in the harmonic approximation, and several research groups have faster approximations. Accuracy for flexible dyes is limited, because the harmonic model fails for large-amplitude motions. The cost also grows quickly with the number of vibrations included.

## Where to start

Begin with rigid dyes, where the harmonic model is known to work well, such as coumarin and rhodamine families. Compute the harmonic Franck-Condon spectrum first, then add a Duschinsky rotation and temperature. Check each step against measurements on rigid dyes before testing flexible ones. Report how the result depends on the cutoff used to truncate the vibrational sum.

## What counts

Meets the target if the peak and band-shape lines both hold on held-out dyes on the stated node. Partial credit goes to a method that gets peak positions right but misses the band shape, or the reverse, provided the results are stated honestly.
