---
id: gpu-radiative-transfer-large-reionization-volumes
title: GPU radiative transfer of ionizing photons over large volumes
short: A radiative transfer code that follows ionizing photons through a very large simulated volume on a graphics card, accurate enough to check faster methods.
field: cosmology
tags:
- radiative-transfer
- reionization
- gpu
- ionizing-photons
- simulation
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Reionization simulations of volumes big enough to capture the largest ionized bubbles could be run routinely, which would test the faster methods that are used for surveys.
target:
- metric: Ionized fraction and the ionized-region power spectrum, max relative difference against a reference radiative transfer code on a 256³ test box, 5 source models
  goal: ≤ 2%
- metric: 'Photon conservation: relative mismatch between emitted and absorbed ionizing photons over a full run, 5 source models'
  goal: ≤ 0.1%
- metric: Wall time for one run on a box of several hundred Mpc at 1024³ cells, one H100 GPU
  goal: ≤ 24 h
compute: A GPU node for development and runs, plus a CPU reference code. A multi-year effort for a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Reionization is driven by ionizing photons that travel through the gas and are absorbed by neutral hydrogen. Following each photon path accurately is a hard problem, because the number of sources and the number of absorbing cells both grow with the box size, and the photons' paths cross the whole volume.

The largest ionized bubbles that matter for 21-cm signals need volumes of several hundred megaparsecs, far bigger than most radiative transfer runs. Accurate codes are limited to small boxes, and approximate methods that cover large volumes need checks against the exact answer.

The problem asks for a GPU radiative transfer code that handles large volumes, conserves photons, and gives ionized fractions and bubble statistics that match a reference code on small boxes.

## Why it matters

Reionization theorists and 21-cm survey teams would use it on day one to check the approximations they use in their predictions. Without a large accurate run, they cannot tell how far their semi-numerical maps can be trusted.

## The benchmark

Status: **needed**.

Reference results come from a CPU radiative transfer code on 256³ test boxes for five source models, fixed before freezing. A held-out set of source models is chosen by the benchmark keepers after freezing, with source counts and spectra not in the training set. The harness compares ionized fractions and bubble statistics, checks photon conservation, and times a 1024³ run on one H100 GPU.

## What exists today

Several radiative transfer codes run on CPUs and some on GPUs, and they are used for careful studies. Their box sizes are limited by memory and by the cost of tracking photons. Photon conservation and convergence with resolution are checked in each study, but a general GPU code that handles very large boxes with a published convergence test is not yet standard.

## Where to start

Start with a single-source test in a small box, and check the photon budget and the ionized fraction against the reference. Add the source population and the frequency-dependent absorption. Use a ray-based method on the GPU, with the photon sources batched by distance. Measure convergence with resolution on the 256³ box, and then scale up to the large volume.

## What counts

Meets the target if all three lines pass on the held-out source models. Partial credit for accurate results on 256³ boxes with the large-volume timing missed, or for photon conservation met on a single source model.
