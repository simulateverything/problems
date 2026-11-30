---
id: intrinsic-alignment-mock-lensing-model
title: Intrinsic alignment forward model for mock lensing catalogs
short: A way to add the tendency of neighbouring galaxies to point in similar directions to mock lensing catalogs, so that this confusing effect can be tested and removed.
field: cosmology
tags:
- intrinsic-alignments
- weak-lensing
- mocks
- shear
- systematics
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Lensing analyses could be tested with a realistic alignment signal in the mocks, which tells teams how much bias their methods leave.
target:
- metric: Intrinsic alignment contribution to the galaxy shape correlation, max relative difference against a hydrodynamical reference for galaxies at redshift 0.2 to 1.2, over 10 halo mass bins
  goal: ≤ 10%
- metric: Wall time to assign alignments to a mock catalog of 10⁸ galaxies, one 64-core CPU node
  goal: ≤ 30 min
- metric: Bias in the recovered cosmological shear signal after the alignment model is removed, against the input mock, one 64-core CPU node
  goal: ≤ 0.5%
compute: CPU work, plus a hydrodynamical reference sample for the training. Several months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weak lensing relies on the assumption that galaxies are randomly oriented before lensing bends their shapes. In reality, nearby galaxies can be aligned with each other or with the large-scale structure, because they formed in the same tidal field. This intrinsic alignment adds a signal that looks like lensing and can bias the inferred cosmology if it is not modelled.

Alignments depend on galaxy type, mass and environment, and they are strongest in some halo mass ranges. Full hydrodynamical simulations include the alignment physics, but they are too expensive to produce many mocks. Simple models assign alignments with a few parameters, and their fit to the full physics is often checked only on a narrow sample.

The problem asks for an alignment model that can be applied to a mock catalog, reproduces the alignment signal of a hydrodynamical reference over the relevant mass and redshift range, and leaves an accurate cosmological shear after removal.

## Why it matters

Lensing survey teams would use it on day one to test their alignment-removal methods. A mock with a known alignment signal shows whether the cosmology they measure is biased.

## The benchmark

Status: **needed**.

Reference alignment signals come from a hydrodynamical simulation that includes galaxy shapes, using a galaxy sample fixed before freezing. A held-out set of halo mass and redshift bins is chosen by the benchmark keepers after freezing. The harness compares the intrinsic alignment contribution to the shape correlation with the reference over 10 mass bins. Bias in the cosmological shear is checked on a mock with the alignment model removed. Timing is measured on one 64-core CPU node.

## What exists today

Hydrodynamical simulations give the most realistic alignment signals, but only for a limited volume and a limited number of galaxies. Simple linear and nonlinear alignment models are used in survey analyses and are fitted to data or to small simulations. They capture the large-scale signal, but the agreement with full physics at the galaxy scale is not well established. A fast model that is validated on a held-out sample is not yet standard.

## Where to start

Start with a linear alignment model, and fit its amplitude to a hydrodynamical reference in one mass bin. Add the dependence on galaxy type and mass, and then the scatter in alignment strength. Test the shear bias on a mock with a known alignment amplitude. Extend the model to the full set of bins and test on the held-out set.

## What counts

Meets the target if all three lines pass on the held-out bins. Partial credit for the alignment signal matched in the large-scale regime only, or for the shear bias met with the alignment signal approximate.
