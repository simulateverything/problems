---
id: ligand-unbinding-kinetics-enhanced-sampling
title: Ligand unbinding rates from enhanced sampling, with honest error bars
short: A method that estimates how fast a drug leaves its protein pocket, using enhanced sampling, and reports the uncertainty of that estimate.
field: biology
tags:
- unbinding
- residence time
- kinetics
- enhanced sampling
- drug binding
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Residence time, the length of time a drug stays bound, could be predicted during the design stage, not only measured after synthesis.
target:
- metric: Unbinding rate vs experimental residence times, 15 held-out protein-ligand series, log10 scale
  goal: RMSE ≤ 0.7 log10 units
- metric: Coverage of the 95% error interval vs experimental residence times, same series
  goal: ≥ 0.8 of ligands
- metric: Wall time per ligand, one H100 GPU
  goal: ≤ 3 days
- metric: Licence
  goal: OSI-approved, builds from source
compute: Each ligand needs roughly one to several GPU-days, with replicas for the error bar.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for the unbinding runs.
- name: PLUMED
  url: https://www.plumed.org
  note: Enhanced sampling tools that can drive the ligand out of the pocket.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A drug stays in its target for a time that can be as important as how tightly it binds. This time, the residence time, depends on how fast the ligand leaves the pocket. Leaving is a rare event, so a plain simulation rarely sees it, and enhanced sampling is needed to speed it up.

The method is hard. The bias that pulls the ligand out can change the path and the barrier, and the result can depend on the choice of progress measure. Error bars on rates from few events are large, and an estimate without one is hard to trust.

The task is to build an open method that estimates ligand unbinding rates from enhanced sampling on held-out series, and that reports error intervals that cover the experimental residence times at the stated level.

## Why it matters

Drug discovery teams who want to optimise how long a drug stays bound, not only how tightly. They use it on day one to rank analogues by predicted residence time, before deciding which ones to make.

## The benchmark

Status: **needed**.

Use protein-ligand series with experimental residence times, and hold out whole series that were not used in development. Run the method with replicas on each ligand, and compute the rate and its interval. Compare the rates with experiment on a log scale and count the intervals that cover the experimental value. Time one ligand on one H100.

## What exists today

Enhanced sampling methods for unbinding have been published for several targets, and they give rates that are often in the right range. Their error bars are rarely checked on held-out series, and the bias can distort the path. Open, documented methods with checked coverage and held-out accuracy are fewer than the published case studies.

## Where to start

Begin with a single series that has good experimental residence times, and test a simple unbinding protocol with a few replicas. Check the progress measure by looking at whether the paths pass a sensible exit route. Build the error interval with replicas and report its coverage on held-out ligands. Expand to more series only after the first one is consistent.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the accuracy target on a few held-out series, with the coverage reported honestly, even if the coverage target is missed.
