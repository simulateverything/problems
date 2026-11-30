---
id: reproducible-global-pdf-fit
title: Reproducible global fit of proton parton distributions
short: An open, rerunnable fit that turns collider and scattering data into the proton's quark and gluon distributions, with honest uncertainties.
field: particle
tags:
- parton-distributions
- global-fit
- collider-physics
- uncertainties
- proton-structure
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Any group could regenerate the proton's parton distributions from the raw data and test a new idea against the same fit, rather than waiting for a new public release.
target:
- metric: χ² per data point on withheld experimental data sets not used in the fit, versus NNPDF or CT fit on the same held-out sets
  goal: ≤ 1.1× reference
- metric: Gluon momentum fraction at the stated scale, relative difference against a published reference fit
  goal: ≤ 2%
- metric: Wall time for a full fit with 500 replicas on one 64-core CPU node
  goal: ≤ 48 h
compute: A full fit runs many replicas over large data sets, with each replica needing many evolution and cross-section calls. Fits run on CPU clusters.
starting_points:
- name: NNPDF
  url: https://github.com/NNPDF/nnpdf
  note: Open global PDF fitting framework used for reproducible fits.
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Standard library for storing and evaluating PDF sets.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Parton distribution functions describe how the momentum of a proton is shared among its quarks and gluons. They cannot be computed from first principles at present, so they are fitted to data from deep inelastic scattering, Drell-Yan production and collider jets. The fits combine many data sets with different systematic errors, and the outcome depends on the parametrization, the data selection and the theory settings.

Groups publish their fits as sets of replicas, and the spread of the replicas gives an uncertainty. Reproducing a fit from raw data is hard, because the theory codes, cuts and data versions must all match. Few independent groups have rerun a full fit from scratch.

The ask is an open fit that takes the stated data sets and theory settings, returns a PDF set with replica uncertainties, and passes a test on withheld data at the level of an established fit.

## Why it matters

Collider predictions at the LHC and future machines depend on PDFs at every step. Physicists use these sets for cross sections, for searches for new particles and for the uncertainty budget of nearly every measurement.

## The benchmark

Status: **needed**.

The benchmark is a set of experimental data sets from deep inelastic scattering and collider measurements, with a fixed split between fit and test data. The held-out part is a set of recent measurements that the fit does not use, published after the code is frozen. The harness computes χ² on these data, compares the gluon momentum fraction with a reference fit, and records the wall time for a 500-replica fit on a 64-core CPU node.

## What exists today

NNPDF, CT and MSHT fits are the main global analyses. They are public as sets of replicas, and NNPDF releases its fitting code. Each fit uses its own data selection, parametrization and theory settings, which makes the spread between groups a useful measure of uncertainty. Full reruns by independent groups are rare, and differences between groups remain at the percent level in some regions.

## Where to start

Begin with a fit to a small set of deep inelastic scattering data, using a standard theory code and a published parametrization. Check that the fit reproduces a published set within the stated tolerance. Then add collider data one set at a time, and record each χ² change. Fix the data selection rule before testing on withheld data.

## What counts

The fit meets the target if its χ² on the withheld data is within the stated factor of the reference, and the gluon fraction matches the published fit. Partial credit goes to a reproduced fit on a subset of the data, with replicas and a documented data selection.
