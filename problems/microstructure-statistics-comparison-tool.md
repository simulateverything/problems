---
id: microstructure-statistics-comparison-tool
title: Tool for comparing simulated and measured microstructures
short: An open tool that checks whether a simulated grain or phase structure has the same size, shape and spacing statistics as a real one.
field: materials
tags:
- microstructure
- statistics
- validation
- image-analysis
- metallography
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Modellers could show, with one command, how close a simulated microstructure is to a micrograph, and report the same measures for every paper.
target:
- metric: Two-point correlation and grain size distribution computed on a known synthetic structure, against the exact values
  goal: Error ≤ 1 %
- metric: Comparison result for one published micrograph set against an independent image analysis package
  goal: Agreement within 5 % on each measure
- metric: Time to analyse a 2048 × 2048 pixel image, one laptop CPU
  goal: ≤ 10 seconds
compute: A laptop is enough. The work is image analysis and summary statistics, with no physics solver.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Researchers who simulate microstructures want to know whether their results look like real ones. The usual approach is to compare a few visual features, or a single number such as the average grain size. That can hide differences in grain shape, size spread and spatial arrangement, which matter for strength and for how the structure evolves.

Standard statistics exist for this, such as the two-point correlation, the grain size distribution and the shape anisotropy. Each is easy to compute, but the methods differ between papers, so results cannot be compared directly.

The ask is a tool that takes a simulated or measured image, computes a fixed set of statistics with documented methods, and reports them in a standard form. It must reproduce exact values on synthetic structures and agree with an independent package on a published micrograph set.

## Why it matters

Computational materials researchers who publish microstructure models would use it on day one. They would run it on their output and on their micrographs, and report the same statistics in their paper.

## The benchmark

Status: **needed**.

Reference data are synthetic structures with known exact statistics, such as a Voronoi tessellation with a known grain size distribution, plus a published set of micrographs analysed by an independent image analysis package. The benchmark keepers hold back a held-out set of micrographs with its analysis that is not released. The harness reports the errors on the exact cases, the agreement on the held-out set, and the time on one laptop CPU.

## What exists today

General image analysis libraries can compute grain areas and two-point correlations, and some groups publish their own scripts. Each script uses different conventions, and few are documented and tested against exact values. No open tool is known to me that gives a fixed, tested set of microstructure statistics with a clear report.

## Where to start

Write the statistics from their definitions, starting with the grain size distribution and the two-point correlation. Test them on a Voronoi structure where the exact value is known. Then compare with an independent package on one published micrograph set, and document each convention. Keep the output in a plain text or JSON format, so that results from different groups can be placed side by side.

## What counts

Meeting the target needs the exact-value test, the agreement on the published set and the run time together. Partial results are a tool that matches exact values on the synthetic structures, and a documented convention set that matches one independent package.
