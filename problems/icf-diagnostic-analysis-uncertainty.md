---
id: icf-diagnostic-analysis-uncertainty
title: Open analysis of implosion diagnostics with full uncertainties
short: Open software that turns raw neutron and X-ray signals from fusion capsule shots into yields and sizes, with honest error bars.
field: plasma
tags:
- diagnostics
- uncertainty
- inertial fusion
- data analysis
- open source
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Shot results could be compared across facilities on the same footing, with error bars that every team can check.
target:
- metric: Neutron yield from synthetic signals with known yield, recovered within stated error bars
  goal: ≥ 90% of cases covered
- metric: Hot-spot size from synthetic X-ray images with known size, error vs truth
  goal: Within 10%
- metric: Wall time to analyze one shot, one laptop CPU
  goal: ≤ 1 min
compute: Analysis of one shot is light and runs on a laptop. The main effort is writing and testing the analysis chain.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After a capsule shot, the measurements come in as raw signals: neutron counts, X-ray images and timing records. Turning these into a yield and a hot-spot size requires calibration, background removal and a model of how the detector responds. Each step adds uncertainty, and the final numbers are often shared without a clear error bar.

Different facilities use different chains, so results from one place are hard to compare with another. The uncertainties are often in private notes, which makes it hard to say whether a small change in yield is real.

This problem asks for open analysis software that takes raw diagnostic signals from capsule shots, returns yields and sizes, and reports full uncertainties. It must recover known values from synthetic signals within the stated error bars.

## Why it matters

Experiment teams and shot reviewers need yields and sizes they can trust across campaigns. On day one, a team would run the analysis on a set of past shots and see whether a change in the drive really changed the yield.

## The benchmark

Status: **needed**.

Reference data are synthetic signals generated from known yields and sizes, with a fixed noise model, plus public raw data from published shots where the analysis is documented. A held-out set of synthetic cases is generated with a fixed seed after the software is frozen, and each is checked against the known truth. Published values are used only as a final consistency check.

The harness reports coverage of the error bars, size error and wall time on one laptop CPU.

## What exists today

Each facility has its own analysis chain for capsule diagnostics, and most are not open. Some analysis methods are published in papers, but the uncertainty handling varies. Honest status: the methods are known, but a shared, open chain with full uncertainties is not widely available.

## Where to start

Write the calibration and background-removal steps as separate, tested modules, and add a detector response model. Use a Monte Carlo or Bayesian method to propagate the uncertainty from each step to the yield. Generate synthetic signals with known truth, and check the coverage of the error bars. Then apply the chain to published raw data and compare with the published values.

## What counts

A chain that meets the coverage and size targets on held-out synthetic cases, and analyzes one shot in a minute on a laptop, meets the goal. Partial credit goes to a chain that covers the yield but not the size, or that runs on one diagnostic only.
