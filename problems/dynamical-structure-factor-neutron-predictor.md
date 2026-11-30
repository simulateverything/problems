---
id: dynamical-structure-factor-neutron-predictor
title: A dynamical structure factor code for frustrated magnets
short: A code that predicts the neutron scattering response of frustrated spin models from a quantum calculation, so theory and experiment can be compared directly.
field: quantum-matter
tags:
- dynamical-structure-factor
- neutron-scattering
- lanczos
- frustrated-magnets
- spectroscopy
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Neutron experimentalists could check a proposed spin model against the measured response, rather than comparing only with simplified spin-wave predictions.
target:
- metric: Dynamical structure factor at 64 energy points on a 24-site triangular cluster, against exact diagonalization, relative error in the integrated weight
  goal: ≤ 10⁻³
- metric: Position of the lowest-energy peak on a 36-site kagome cluster, against a converged reference, absolute error
  goal: ≤ 0.02 J
- metric: Wall time for one dynamical structure factor on a 36-site cluster, one 32-core CPU node
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-hours on a 24-site cluster. The 36-site case needs a large memory node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutron scattering measures how spins respond to a probe, as a function of energy and momentum. The dynamical structure factor is the quantity that the instrument records. For frustrated magnets, it contains broad continua rather than sharp spin waves, and simple theories often fail to reproduce its shape.

A quantum calculation of the structure factor needs the ground state and its excitations on a finite cluster. The continued-fraction Lanczos method gives the response at many energies from a single run, but the cluster size and the broadening used to draw the spectrum can change its appearance.

The task is to write a code that takes a frustrated spin model on a cluster and returns the dynamical structure factor with a stated broadening, matched against exact results on small clusters and against a converged reference on larger ones.

## Why it matters

Neutron scattering groups studying frustrated magnets would use it on day one to test a spin model against a measured spectrum, which is the usual way to decide whether a candidate model is right.

## The benchmark

Status: **needed**.

Exact diagonalization on a 24-site triangular cluster gives the reference structure factor. The 36-site kagome peak position is compared with a converged result from an independent code, on held-out exchange parameters chosen by the benchmark keepers after the code is frozen. Reference hardware is one 32-core CPU node. The harness reports the weight error, the peak-position error and the run time.

## What exists today

Lanczos-based structure factors are standard in exact-diagonalization codes and are used in many published comparisons with neutron data. Broadening choices vary between papers, and comparisons are often not like-for-like. An open code with a documented broadening convention and reference spectra is not common.

## Where to start

Compute the ground state of a 12-site triangular cluster and check the structure factor against exact diagonalization. Add the continued-fraction Lanczos step for the response, and compare the integrated weight. Fix the broadening convention, and test how the peak shape depends on it. Then move to 36 sites and compare the peak positions on held-out parameters.

## What counts

Meets the target if the weight, peak-position and time lines hold on held-out parameters. Partial credit goes to exact agreement on a 12-site cluster and to a 24-site structure factor that matches the integrated weight.
