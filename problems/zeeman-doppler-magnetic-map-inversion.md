---
id: zeeman-doppler-magnetic-map-inversion
title: Fast magnetic surface map inversion from polarised starlight
short: A method that reads the magnetic field across a star's surface from the polarisation of its light.
field: astrophysics
tags:
- zeeman-doppler
- stellar-magnetism
- spectropolarimetry
- inversion
- magnetic-maps
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Surface magnetic maps of many stars could be made routinely, which would show how fields differ between stars of different ages and masses.
target:
- metric: Recovered surface field map vs the injected map on synthetic data, correlation
  goal: ≥ 0.9
- metric: Recovered field strength vs injected strength, bias
  goal: ≤ 10%
- metric: Time for one star's inversion from a full set of Stokes profiles, one 16-core CPU node
  goal: ≤ 10 min
compute: Each inversion runs on a 16-core node for minutes. A survey of a few hundred stars takes a few days of node time.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A magnetic field changes the polarisation of starlight in ways that depend on where on the star the field lies. Zeeman Doppler imaging uses time series of polarised spectra, taken as the star rotates, to build a map of the field across the surface. The problem is hard, because many different maps fit the same data equally well, and the fit must balance the data against a smoothness prior. The standard method is slow and needs careful tuning for each star. The task is to write an inversion code that recovers surface field maps from synthetic Stokes profiles, with the injected map known, and does so quickly enough for a survey. The map must be recovered accurately, not just fit the data.

## Why it matters

Magnetic maps show how a star's field is organised, which matters for angular momentum loss and planetary space weather. A fast, tested code makes these maps available for a sample of stars instead of a few.

## The benchmark

Status: **needed**.

The reference values are the known input maps used to generate the synthetic Stokes profiles, with a published radiative transfer code for polarised spectra. Synthetic Stokes profiles are generated from known surface field maps with a radiative transfer code for polarised spectra, over a full stellar rotation. The held-out maps are generated after the inversion code is frozen and differ in complexity from the training set. The harness reports the correlation between recovered and injected maps, the field strength bias, and the run time on a 16-core node.

## What exists today

Zeeman Doppler imaging codes are used on many stars. They recover large-scale fields well and are less reliable for small-scale structure. Inversions take hours per star and need manual choice of regularisation. Automatic choices exist but have been tested on a small number of synthetic maps.

## Where to start

Begin with a simple dipole map and synthetic Stokes profiles at a few rotation phases. Run the inversion with a fixed regularisation and check the recovered map. Add more phases and a more complex map. Then automate the choice of the smoothing weight and check that it holds across the held-out maps.

## What counts

Meeting the target means a map correlation of 0.9 or above on held-out synthetic maps and a field strength bias under 10%, in ten minutes on one 16-core node. Partial credit goes to a code that recovers large-scale fields only.
