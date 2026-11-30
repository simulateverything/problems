---
id: peptide-ensembles-from-nmr-shifts
title: Peptide shape ensembles that fit NMR chemical shifts on a laptop
short: A fast tool that finds the likely shapes of a short peptide, checked against its NMR fingerprint, on an ordinary computer.
field: biology
tags:
- peptides
- nmr
- chemical shifts
- ensembles
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Peptide drug teams could check the likely shapes of candidate peptides in an hour, before choosing which ones to make.
target:
- metric: RMSD to measured backbone Cα chemical shifts on held-out peptides, against experimental NMR data
  goal: ≤ 1.0 ppm
- metric: Fraction of measured J-coupling values reproduced within 1 Hz by the ensemble, held-out peptides
  goal: ≥ 80%
- metric: Wall time for a 20-residue peptide with a 1,000-member ensemble, one 8-core laptop CPU
  goal: ≤ 15 min
compute: Building and validating the method needs a few hundred CPU-hours on public peptide data. Each peptide then runs on a laptop.
starting_points:
- name: BMRB
  url: https://bmrb.io
  note: Public archive of measured NMR chemical shifts and couplings.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Short peptides are flexible, so they do not hold one shape. Their nuclear magnetic resonance (NMR) signals, which record the local chemical environment of each atom, reflect an average over many shapes. Matching those signals is the best way to check whether a model's ensemble is right.

Current methods for predicting chemical shifts from a structure are good enough for rough checks but not for choosing between ensembles. Building ensembles that span the real range of shapes, without long simulations, is where most approaches fall short. Many need a large cluster for what should be a routine check.

The problem asks for a tool that takes a peptide sequence and returns a weighted set of shapes that reproduces its measured chemical shifts and couplings. It should run on a laptop, so a chemist can use it at the bench, and it should say when the measured data cannot be fitted.

## Why it matters

Peptide chemists and drug discovery teams compare the shapes of candidate peptides before they synthesise them. On day one, a chemist would run the tool on a shortlist and check which candidates have the shape they need.

## The benchmark

Status: **needed**.

Reference data are measured backbone chemical shifts and couplings from the BMRB archive, for peptides not used in method development. Peptides are held out by sequence family, and the final score uses a blind set of recent measurements held by the benchmark keepers. The harness reports shift RMSD, coupling coverage and wall time. Speed is measured on one 8-core laptop-class CPU.

## What exists today

Chemical shift predictors give useful estimates for folded proteins, and peptide ensemble methods exist that use simulation or reweighting. Both need considerable computing, or give loose matches to short-peptide data. Shift prediction errors are often comparable to the differences between ensembles, so the two can be hard to separate. Few open tools are designed for quick use on short peptides.

## Where to start

Use a fast shift predictor as the scoring function, and generate candidate shapes from a coarse model with torsion sampling. Reweight the candidates against measured shifts and couplings, with a penalty against overfitting. Calibrate the predictor on public peptide data first. Keep the whole pipeline in one command so chemists can run it without help.

## What counts

Full credit needs all three targets, including the laptop runtime on the stated CPU. Partial credit goes to a tool that meets the shift target on held-out peptides and reports when the coupling data are inconsistent with the shifts.
