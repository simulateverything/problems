---
id: batched-oscillation-probability-kernel
title: Batched GPU neutrino oscillation probabilities in uniform matter
short: Neutrinos change flavour as they travel, and this tool computes those change probabilities for millions of energies and distances at once on a graphics chip.
field: particle
tags:
- neutrino oscillation
- matter effect
- gpu
- probability
- batched
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Oscillation fits could evaluate the full event rate in a detector for every parameter point in a scan, instead of using coarse binned approximations.
target:
- metric: Maximum absolute difference in the oscillation probabilities from an exact diagonalisation reference, over 10⁶ fresh energy and baseline points in constant matter
  goal: ≤ 10⁻⁹
- metric: Wall time for 10⁶ probability evaluations, three flavours, one H100 GPU
  goal: ≤ 0.1 s
- metric: Wall time for the same evaluations on one 64-core CPU node
  goal: ≤ 5 s
compute: A GPU workstation and a generator of random energy, baseline and density points. An attempt is a few weeks of engineering and testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutrino made in one flavour, such as an electron neutrino, can be found later as another flavour. This oscillation depends on the energy, on the distance travelled and on the mixing parameters. When the neutrino passes through matter, the electrons in the matter change the oscillation through the matter effect, and the size of the change depends on the matter density.

For a constant density, the probabilities follow from diagonalising a three-by-three matrix at each energy. This is exact, but it has to be repeated for every energy, baseline and parameter value that an analysis uses. Oscillation fits need these probabilities many times over, and the cost adds up quickly.

The task is to write a GPU code that evaluates the three-flavour oscillation probabilities in constant matter for many points at once, and that agrees with an exact reference to very high precision.

## Why it matters

Oscillation physicists in accelerator and reactor experiments use these probabilities in every fit. On day one, a group could replace its probability code with the GPU version and compare the predicted event rates bin by bin.

## The benchmark

Status: **needed**.

The reference is an exact diagonalisation of the three-flavour Hamiltonian in constant matter, as implemented in a public flavour-evolution code. A fresh set of energy, baseline and density points is generated after the code is frozen. The harness reports the largest absolute difference from the reference probabilities.

Speed is measured on one NVIDIA H100 GPU and on one 64-core CPU node, using the same points.

## What exists today

Analytic and numerical codes for three-flavour oscillation in matter are widely used, and exact diagonalisation is standard. Batched GPU versions exist inside some experiment software, but they are tied to specific parameter sets and are not usually checked against an exact reference across the full range of energies and densities.

## Where to start

Write a reference using exact diagonalisation for a few energies and densities, and check it against the public flavour-evolution code. Then implement the same calculation for many points on the GPU, and compare every output with the reference. Check the precision near resonances, where the eigenvalues are close, and use a stable formula there. Finally, time the batched evaluation on the full sample.

## What counts

A solution meets the target if its maximum difference from the reference is at most 10⁻⁹ and it meets the GPU timing goal. Partial credit is given for a correct CPU batched version, with the GPU timing reported.
