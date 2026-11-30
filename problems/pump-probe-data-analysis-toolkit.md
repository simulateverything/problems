---
id: pump-probe-data-analysis-toolkit
title: A toolkit to fit pump-probe traces with model response functions
short: An open toolkit that fits measured pump-probe signals with physical models, and says which models the data can and cannot separate.
field: quantum-matter
tags:
- pump-probe
- data analysis
- fitting
- model comparison
- ultrafast
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Experimental groups could test several physical models on the same trace, and see which ones the data support.
target:
- metric: Recovered relaxation times vs known values on synthetic traces with added noise, relative error
  goal: ≤ 5 %
- metric: Model selection on a set of 40 measured traces with public data, agreement with the published choice
  goal: ≥ 90 % of traces
- metric: Fit time for 40 traces, one 8-core laptop CPU
  goal: ≤ 2 min
compute: Nonlinear fits over a few parameters per trace, with many restarts. A laptop CPU is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open Python tools for nonlinear fitting and optimisation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A pump-probe trace is a curve, and the same curve can be explained by several models. A single exponential decay, a sum of two decays, or a model with a slow bottleneck can all look similar within noise. Choosing among them is often done by eye or by a fit that looks good, and that can mislead.

The task is a toolkit that takes a measured pump-probe trace, fits a library of standard response models, and reports which models the data support and by how much. It should estimate the uncertainty of each fitted time, and warn when two models cannot be told apart.

The toolkit is a practical aid. It does not replace theory, but it makes the link between a model and the data explicit and testable.

## Why it matters

Groups that run ultrafast experiments need to compare models on their traces. A shared toolkit gives consistent fits, and makes it harder to report a relaxation time that the data cannot support.

## The benchmark

Status: **needed**.

Reference data come from synthetic traces generated from known models with known noise, plus a set of published pump-probe traces with the model choices reported by the original authors. The benchmark uses synthetic parameters fixed after the code is frozen, and a second set of public traces held back for the final check. The harness reports the recovered times, the model agreement, and the fit time.

## What exists today

Standard fitting tools can fit exponential sums to pump-probe traces, but they do not compare models with a consistent statistical criterion or flag indistinguishable models. Each group usually writes its own fitting routines, and the choices are seldom shared.

## Where to start

- Write the fit for a single exponential and a sum of two exponentials, and test on synthetic traces.
- Add an information criterion and uncertainty estimates from the fit covariance.
- Build a library of standard models with a clear naming scheme.
- Test on published traces, and report disagreements with the original choice.

## What counts

Meeting the recovery and model-selection targets earns full credit. A working fit with uncertainty estimates on synthetic traces earns partial credit.
