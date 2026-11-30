---
id: excited-state-spectroscopy-tool
title: Automated excited-state hadron spectroscopy from correlators
short: A tool that pulls the masses of excited hadrons out of noisy lattice correlation functions, with honest error estimates.
field: particle
tags:
- lattice-qcd
- spectroscopy
- correlators
- variational-method
- hadrons
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could scan many channels for resonances and check each result against the same error procedure, rather than hand-tuning fits for each channel.
target:
- metric: Recovered masses of the lowest four states in a synthetic correlation matrix with known spectrum, relative error
  goal: ≤ 1%
- metric: Coverage of 68% confidence intervals on 500 synthetic datasets with injected noise
  goal: 68% ± 3 points
- metric: Wall time for one channel with a 20 × 20 correlator matrix on a 64-core CPU node
  goal: ≤ 5 min
compute: Most of the work is in analysis, not generation. The tool needs stored correlator matrices and runs on a CPU node.
starting_points:
- name: Chroma
  url: https://github.com/JeffersonLab/chroma
  note: Lattice QCD code that produces the hadron correlators used in this analysis.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hadrons are bound states of quarks and gluons. The ground state is the lightest, but many excited states exist, and some of them are short-lived resonances. On a lattice, these masses are read off from correlation functions, which fall off in time as sums of exponentials. The lightest states dominate at late times, so the excited states hide under statistical noise that grows with time.

The usual remedy is a matrix of correlators built from many operators, followed by a generalized eigenvalue problem. That method is sensitive to the choice of time slices, the operator basis and the way noise is handled. Analysts today often tune these choices by hand for each channel, and the error bars depend on that choice.

The ask is a tool that takes a correlator matrix and returns a set of excited-state masses with error bars that pass a coverage test on synthetic data. It should also report when the data are too noisy to resolve a state.

## Why it matters

Lattice groups use these masses to identify resonances, to compare with experimental spectra and to test quark models. Automated, validated analysis would let them scan many channels quickly and avoid one-off fitting choices that are hard to reproduce.

## The benchmark

Status: **needed**.

The benchmark creates synthetic correlator matrices with known spectra, operator overlaps and noise levels that mimic realistic lattice statistics. The held-out part is a set of spectra and noise models generated after the tool is frozen. The harness reports the recovered masses against the true values and checks confidence interval coverage on 500 datasets. Reference hardware is a 64-core CPU node. Real lattice correlators from public ensembles are added as a secondary check.

## What exists today

Variational analysis with generalized eigenvalue problems is a standard method, and several lattice groups have their own analysis codes that are not public. Bootstrap and jackknife error estimates are routine. Excited-state masses are usually well determined for the lowest few states in a channel. Reliable determination of higher states, and of resonance properties near thresholds, remains hard, and results often depend on analyst choices.

## Where to start

Write a generator for synthetic correlator matrices with known spectra and realistic noise. Implement the variational method with a range of time slices and operator sets, and pick the choices by a stability criterion that you fix before testing. Use bootstrap resampling with correlated noise in the error bars. Run the coverage test first, then move to real correlators from a public lattice ensemble, and compare with published masses.

## What counts

The tool meets the target if it recovers the four lowest states within the stated error and its intervals have the stated coverage. Partial credit goes to correct ground-state masses with calibrated errors, and to a tool that flags channels where the excited states cannot be resolved.
