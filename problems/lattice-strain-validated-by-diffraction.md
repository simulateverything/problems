---
id: lattice-strain-validated-by-diffraction
title: Grain-scale lattice strains checked against X-ray diffraction
short: A full-field model that predicts how the crystal lattice in each grain stretches under load, and can be checked against X-ray measurements of the same sample.
field: mechanics
tags:
- lattice strain
- x-ray diffraction
- crystal plasticity
- in situ testing
- validation
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could read the grain-level stresses from an in situ test and compare them directly with a model, instead of relying on averaged data.
target:
- metric: Grain-averaged lattice strain against high-energy X-ray diffraction data for 200 grains in a held-out sample, mean absolute error
  goal: ≤ 2 × 10⁻⁴ strain
- metric: Macroscopic stress-strain curve against the same test, held-out load path, relative error
  goal: ≤ 5 %
- metric: Wall time for the full sample model to 2 % strain, one 128-core CPU node
  goal: ≤ 48 h
compute: Each validation run needs a full-field model on a CPU cluster for a day or two. Calibration runs add several hundred core-days. Experimental data come from a synchrotron beamline, so access is limited.
starting_points:
- name: DAMASK
  url: https://damask.mpie.de
  note: A full-field solver that can output grain-level strains and stresses for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a metal is loaded, its crystal lattice stretches a little in each grain. X-ray diffraction can measure this lattice strain grain by grain, and in principle gives a direct check on a crystal plasticity model. This is much more detailed than a stress-strain curve, which only gives the average over the whole sample.

In practice, models and measurements disagree in ways that are hard to interpret. Measurements average over a volume that is not exactly the modelled one, and the grain positions must be matched. Models also depend on hardening parameters that are fitted to the same macroscopic data, so they can look right while the grain-level detail is wrong.

The task is a full-field model that reproduces grain-averaged lattice strains and the macroscopic curve for a sample not used in fitting. The grains in the model must be matched to the diffraction data in a reproducible way.

## Why it matters

Experimentalists and model developers use grain-level strain data to judge which hardening laws are right. A validated model lets them trust grain-scale predictions for alloys that are costly to test in situ.

## The benchmark

Status: **needed**.

Reference data are high-energy X-ray diffraction lattice strains for about 200 grains of a polycrystalline metal under a fixed load path, with a held-out sample measured after the model is frozen. Macroscopic curves come from the same test.

The harness compares grain-averaged lattice strains and the macroscopic curve with the held-out data, and times one full run to 2 % strain on a 128-core CPU node.

## What exists today

Full-field models have been compared with diffraction data for a few metals and loading types. Agreement is usually good for average strain and worse for the spread of strain across grains. Few studies report a held-out sample, and the grain matching is often done by hand.

## Where to start

Start with a small sample of a single-phase metal with a known grain map from the diffraction data. Build the full-field model from the grain map, calibrate the hardening only on the macroscopic curve, and compare the lattice strains. Then add a held-out sample, match grains automatically, and compare again. Report the spread of errors across grains, not only the mean.

## What counts

A model that meets all three targets counts as a full solution. Partial credit is given for a model that matches the grain-averaged lattice strains of a held-out sample within the stated error, or that matches the macroscopic curve while reporting grain-level errors.
