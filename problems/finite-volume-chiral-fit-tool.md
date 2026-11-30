---
id: finite-volume-chiral-fit-tool
title: Automated finite-volume and chiral extrapolation for hadron masses
short: A tool that corrects lattice hadron masses for finite box size and quark mass, with error bars that include the fit choices.
field: particle
tags:
- lattice-qcd
- chiral-perturbation-theory
- extrapolation
- finite-volume
- fitting
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Lattice results from many ensembles could be combined on one footing, so new results could be compared with experiment without manual tuning of each fit.
target:
- metric: Recovered infinite-volume, physical-quark-mass hadron masses on synthetic ensembles with known chiral parameters, relative error
  goal: ≤ 0.5%
- metric: Coverage of 68% intervals on 500 synthetic data sets generated with the true fit model
  goal: 68% ± 3 points
- metric: Wall time for a full fit across 12 ensembles on a laptop CPU
  goal: ≤ 2 min
compute: Fits are cheap. The cost is in the number of ensembles and the number of fit choices tested.
starting_points:
- name: Chroma
  url: https://github.com/JeffersonLab/chroma
  note: Lattice QCD code that produces the hadron masses to be extrapolated.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lattice simulations run in a box of finite size and at quark masses that are heavier than the physical values. Both differences bias the hadron masses, and the bias must be removed before results can be compared with experiment. Chiral perturbation theory gives the expected form of the dependence on quark mass, and finite-volume formulas give the leading size effects, but the coefficients must be fitted to lattice data.

In practice, groups choose which terms to keep, which ensembles to include and how to combine fits at different orders. These choices can shift the final number by more than the statistical error, and the outcome is hard to reproduce from the paper alone.

The ask is a tool that takes masses from many ensembles, selects the fit model by a rule fixed in advance, and returns physical-point values with error bars that include the model choice.

## Why it matters

Physical-point hadron masses and decay constants are the inputs to comparisons with experiment, to Standard Model tests and to input values used in flavor and neutrino analyses. A transparent, reproducible extrapolation would let other groups check or update these inputs.

## The benchmark

Status: **needed**.

Synthetic data sets are generated from chiral and finite-volume formulas with known parameters, then perturbed with noise that matches typical lattice errors. The held-out part is a set of parameter values and ensemble layouts generated after the tool is frozen. The harness reports the recovered physical values and the interval coverage over 500 data sets. Published lattice masses from public ensembles are added as a secondary check.

## What exists today

Groups use chiral perturbation theory fits with model averaging, and the FLAG review summarizes the state of the art for many quantities. Public fitting codes exist in several forms, but most analyses are hand-built. The main gap is a fully automated, validated procedure that produces error bars including model choice, with the same rules applied to every quantity.

## Where to start

Write a generator for synthetic masses with known chiral and finite-volume coefficients. Implement the leading-order and next-to-leading-order fit forms, with a fixed rule for which terms to keep. Build a model-averaging step, and check the coverage test first. Then apply the tool to a public set of ensemble masses and compare with the published physical-point values.

## What counts

The tool meets the target when its physical-point values and intervals pass the synthetic tests within the stated tolerance. Partial credit goes to a correct, reproducible fit on the synthetic data, and to a tool that reports when the data cannot constrain the fit.
