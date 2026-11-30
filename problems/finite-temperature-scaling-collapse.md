---
id: finite-temperature-scaling-collapse
title: A finite-temperature scaling analysis for quantum critical points
short: A tool that collapses data taken at finite temperature near a quantum critical point onto one curve, to read off its exponents.
field: quantum-matter
tags:
- finite temperature
- quantum criticality
- scaling collapse
- dynamical exponent
- universality
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Thermodynamic and transport data near quantum critical points could be tested against one scaling law, with the temperature range set by the data.
target:
- metric: Exponents recovered from synthetic finite-temperature data with known scaling form, relative error
  goal: ≤ 2 %
- metric: Collapse quality on published finite-temperature data for 3 standard models, measured by the fit residual
  goal: Within the reported scatter of the published fits
- metric: Fit time for 20 temperature curves, one 8-core laptop CPU
  goal: ≤ 5 min
compute: Nonlinear fits to a scaling function over several temperatures and couplings. A laptop is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open Python tools for nonlinear fitting.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Near a quantum critical point, the temperature sets a scale of its own. Quantities such as the specific heat or the susceptibility follow a scaling form, where temperature and the distance from the critical point enter together. Measuring the exponents means finding the form that collapses the data.

The collapse is more complicated than in the zero-temperature case, because the dynamical exponent and the upper critical dimension can enter. The choice of temperature range and of fitting function changes the exponents, and a poor choice can make an incorrect collapse look convincing.

The task is a tool that fits the finite-temperature scaling form to data, chooses the temperature range from the data, and reports exponents and a clear measure of collapse quality. It should work on synthetic and published datasets.

## Why it matters

Experimentalists who measure specific heat or susceptibility near a quantum critical point use the scaling form to identify its universality class. A consistent tool would make those identifications comparable across materials.

## The benchmark

Status: **needed**.

Reference data come from synthetic datasets built from a known scaling form, and from published finite-temperature data for three standard models with the reported exponents. The benchmark uses synthetic parameters fixed after the tool is frozen, and a second set of published datasets kept back for the final check. The harness reports the recovered exponents, the collapse residual against published scatter, and the fit time.

## What exists today

Scaling analyses at finite temperature are common in the literature, and fits are usually done with custom scripts. Temperature range selection is often subjective, and the collapse quality is rarely measured in a standard way. Few open tools cover the full analysis.

## Where to start

- Generate synthetic data from a known scaling function, and test the fit with a fixed temperature range.
- Add a rule for choosing the temperature range, and test how the exponents change with it.
- Define a collapse residual, and compare it with the published scatter on a standard model.
- Test on published data and report the results.

## What counts

Meeting the synthetic recovery target and the published-scatter target earns full credit. A tool that recovers the exponents on synthetic data earns partial credit.
