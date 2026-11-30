---
id: dmft-spectra-arpes-bridge
title: A bridge from DMFT spectral functions to measured ARPES
short: A tool that takes DMFT spectral functions and produces ARPES-like spectra that can be set beside measured data.
field: quantum-matter
tags:
- dmft
- arpes
- spectral function
- correlated metal
- comparison
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Theory and experiment could be compared at the level of the spectra, with the same resolution and background treatment on both sides.
target:
- metric: Quasiparticle peak position and width vs the input DMFT spectral function, after the bridge, absolute error
  goal: ≤ 5 meV
- metric: Agreement of the bridged spectrum with a reference calculation for a two-band model, relative error in the integrated intensity
  goal: ≤ 2 %
- metric: Wall time for a full momentum-energy map from a DMFT output, one 8-core laptop CPU
  goal: ≤ 5 min
compute: Interpolation of spectral functions to a momentum grid and a convolution step. A laptop is enough.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open toolkit whose DMFT outputs are the natural input for the bridge.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dynamical mean-field theory gives spectral functions for correlated metals, which describe how electrons are distributed in energy. Experiments such as ARPES measure related quantities, but with resolution, background and matrix element effects that theory usually ignores. Comparing the two directly is therefore hard, and often done by eye.

A bridge tool would take the DMFT spectral function and apply the same steps an experiment applies, so that the two can be compared on equal terms. It must keep the spectral weight consistent and must not invent features that come from the resolution step.

The task is a tool that turns a DMFT spectral function into a simulated momentum-resolved map, with resolution and background options, and checks that the peaks and weights are preserved.

## Why it matters

Groups who combine DMFT with ARPES data use this step to judge whether a model explains the measured quasiparticle features. A common bridge makes those judgements consistent across studies.

## The benchmark

Status: **needed**.

Reference data come from DMFT spectral functions for a two-band model and a reference calculation of the same spectra with the same resolution model. The benchmark uses model parameters fixed after the tool is frozen, and a second set of parameters held back for the final check. The harness reports the peak position and width errors, the intensity error, and the run time for a map on one reference laptop.

## What exists today

DMFT codes produce spectral functions routinely, and ARPES simulators exist for simple models. Few tools connect the two with a documented resolution and background treatment. Comparisons in published work often use different assumptions for each.

## Where to start

- Take a known DMFT spectral function for a simple metal, and apply a resolution step.
- Check that the peak positions and the integrated weight are preserved.
- Add a background and a matrix element option, and test them.
- Compare the bridged spectrum with the reference for a second model.

## What counts

Meeting the peak and intensity targets on the held-out parameters earns full credit. A bridge that preserves peak positions and weights for one model earns partial credit.
