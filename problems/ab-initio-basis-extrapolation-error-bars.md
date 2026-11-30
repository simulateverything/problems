---
id: ab-initio-basis-extrapolation-error-bars
title: Extrapolation with honest error bars for ab initio energies
short: A tool that estimates the converged energy of a nucleus from calculations in small model spaces, and says how sure it is.
field: nuclear
tags:
- extrapolation
- uncertainty
- ab-initio
- model-space
- nuclear-structure
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Users could report a converged energy with a defensible error bar without running the largest model space, which saves most of the compute.
target:
- metric: Extrapolated ground-state energy vs. fully converged value, held-out nuclei with A = 4 to 16
  goal: ≤ 1 MeV
- metric: Fraction of held-out cases where the true value lies inside the stated 95% interval
  goal: ≥ 90%
- metric: Run time for one extrapolation from energies already computed, a laptop CPU
  goal: ≤ 1 min
compute: Needs only the energies that codes already produce for a series of model spaces. Runs in minutes on a laptop CPU, once the input calculations are done.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ab initio calculations are done in a series of model spaces of growing size, and the energy changes at each step. The last step is never fully converged, so a physicist has to guess how much energy is still missing. Simple rules, such as fitting an exponential, are common, but they often give error bars that are too small. The problem asks for a tool that takes the energies from several model-space sizes and returns an estimate of the converged value with a statistically honest interval. It should decide which points are reliable, reject unstable fits, and report when no trustworthy estimate exists. It should be easy to attach to any code that writes energies by model-space size.

## Why it matters

Theorists use the converged energy to compare with experiment and with other interactions. On day one, a user runs the tool on a finished model-space series and gets a value with an interval that can go straight into a paper.

## The benchmark

Status: **needed**.

Reference values come from calculations in model spaces large enough to be converged, or from published converged energies for the same interaction. The harness fits the tool on the smaller model spaces, then checks the estimate against the large-space value. Part of the test set is fixed beforehand. A held-out set of nuclei and interactions, chosen by the benchmark keepers after the tool is frozen, is used for the final score. The harness measures error, interval coverage, and run time on a laptop CPU.

## What exists today

Most groups extrapolate by hand, with an exponential or power-law fit to the last few model spaces. Such fits work well when the series is smooth, but they can be badly off when it is not. Statistical methods that give error bars exist in the literature, but few are packaged as open tools that many codes can read. Extrapolation errors are often comparable to the other uncertainties, and users rarely report the spread of reasonable fits.

## Where to start

Collect energies from a few light nuclei for several model-space sizes, and plot the convergence. Fit a few simple forms, such as exponential and power-law models, and compare their predictions on a series where the answer is known. Next, use a Bayesian or bootstrap approach to turn the spread of fits into an interval, and check the coverage on a test set. Add a rule that rejects a series when the last steps are not yet in the asymptotic regime. Write the tool so it reads a plain text table from any code.

## What counts

The target is met when the estimates lie within 1 MeV on the held-out nuclei, the 95% intervals cover the true value in at least 90% of cases, and a run takes under a minute. Partial credit goes to correct estimates on the light nuclei alone, or to a tool that correctly flags unreliable series without giving a number.
