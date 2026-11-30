---
id: finite-size-scaling-collapse-fitter
title: A finite-size scaling fitter that handles corrections
short: A tool that finds a phase transition's critical point and exponents from finite-size data, including the small corrections that bias simple fits.
field: quantum-matter
tags:
- finite-size scaling
- critical exponents
- data collapse
- corrections to scaling
- quantum phase transition
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Critical exponents from small-system runs could be reported with honest error bars and consistent correction terms.
target:
- metric: Critical point and exponent recovered from synthetic finite-size data with known corrections, relative error
  goal: ≤ 1 %
- metric: Exponent agreement with published values for 5 standard models, absolute difference
  goal: ≤ 0.02
- metric: Fit time for a dataset of 50 system sizes and 20 couplings, one 8-core laptop CPU
  goal: ≤ 1 min
compute: Nonlinear least-squares fits over a few dozen parameters, with bootstrap resampling for errors. A laptop CPU is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open Python tools for nonlinear fitting and optimisation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Near a quantum phase transition, the behaviour of a finite system depends on its size and on how far it is from the critical point. Finite-size scaling uses this to collapse data for many sizes onto one curve, and reads off the critical point and the exponents from the collapse.

In practice, the fit is biased by corrections to scaling, which are small terms that depend on size and are easy to mishandle. Different choices of correction can give different exponents, and the errors are often understated.

The task is a fitter that performs a scaling collapse, includes correction terms in a controlled way, and reports the critical point, the exponents and their errors. It should recover known answers on synthetic data and agree with published values on standard models.

## Why it matters

Researchers who run quantum simulations of finite lattices use this step to turn numbers into exponents. A shared fitter makes the choice of corrections visible, and gives reproducible error bars.

## The benchmark

Status: **needed**.

Reference data come from synthetic datasets with known critical points, exponents and corrections, plus published finite-size data for five standard models with their reported exponents. The benchmark uses synthetic parameters fixed after the code is frozen, and a second set of published datasets held back for the final check. The harness reports the recovered values, the agreement with published exponents, and the fit time.

## What exists today

Standard collapse fits are widely used, and many groups write their own. Correction terms are often chosen by hand, and error bars are sometimes taken from a single fit. Open, tested tools exist for parts of the job, but few cover the full pipeline with consistent error analysis.

## Where to start

- Write the collapse for a single coupling with no corrections, and test on synthetic data.
- Add one correction term, and see how the exponent shifts.
- Add a bootstrap over the data to estimate errors, and check the coverage on synthetic data.
- Test on published finite-size data for a standard model.

## What counts

Meeting the synthetic recovery and published-agreement targets earns full credit. A correct collapse fit on synthetic data, with error bars, earns partial credit.
