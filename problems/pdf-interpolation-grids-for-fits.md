---
id: pdf-interpolation-grids-for-fits
title: Interpolation grids that make PDF-dependent cross sections fast
short: Precomputed grids that let fits recompute collider cross sections for new PDFs in milliseconds, instead of rerunning the full calculation.
field: particle
tags:
- interpolation-grids
- pdf-fits
- cross-sections
- numerical-methods
- collider-physics
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: PDF fits could include many more collider data sets and check every new parametrization against all of them in a single run.
target:
- metric: Cross section from the grid against the full calculation, for a new PDF set not used to build the grid, relative difference
  goal: ≤ 0.1%
- metric: Time to evaluate one data set for a new PDF set, one 64-core CPU node
  goal: ≤ 10 ms
- metric: Storage for grids covering 20 standard collider data sets
  goal: ≤ 5 GB
compute: Building grids is the main cost, and it is done once per calculation. Evaluation is cheap.
starting_points:
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Library that supplies the PDF sets used to test the grids.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Computing a collider cross section means convolving the PDFs with a partonic cross section for every bin of the data. The calculation is slow, and fits need it for many PDF replicas and parametrizations, so the cost adds up quickly. Interpolation grids solve this by storing the partonic cross sections on a grid in momentum fraction and scale, once. The PDF then enters through a fast convolution with those stored numbers.

The grids must be accurate across the kinematic range, and they have to handle scale choices and new calculation orders. Grid formats and interpolation schemes differ between tools, and a grid built for one setup may not match another.

The ask is a grid format and a builder that reproduce the full cross section for new PDF sets to the stated tolerance, and that run fast enough to let a fit use many data sets at once.

## Why it matters

Global PDF fits compare their predictions with dozens of collider data sets. Fast grids turn these comparisons from a bottleneck into a routine step, which speeds up every fit that uses collider data.

## The benchmark

Status: **needed**.

The reference is the full cross section computed with an established calculation at the same order, for a set of standard collider data sets. The held-out part is a set of new PDF sets released after the grids are built, which the grids were not tuned on. The harness compares grid and full results, measures evaluation time and storage. Reference hardware is one 64-core CPU node.

## What exists today

Grid-based methods are standard in PDF fitting, and several codes build and store them in widely used formats. Accuracy is generally good, but grids built for specific scales or orders need rebuilding for new choices. A single, open format that is easy to extend and to validate across calculations is still a work in progress.

## Where to start

Build a grid for one simple collider process at leading order, and compare with the full calculation on a public PDF set. Extend to next-to-leading order and to two scales. Check the interpolation error on a PDF set the grid was not built with. Measure evaluation time as the number of data sets grows.

## What counts

The builder meets the target if grid results match the full calculation for new PDFs within the stated tolerance, with the stated timing and storage. Partial credit goes to a correct grid for one process at a fixed order, and to a validated interpolation error on held-out PDFs.
