---
id: relativistic-thin-disk-continuum-fit
title: Fast relativistic thin-disk spectrum model for spin measurements
short: A quick model of the light from a thin accretion disk, with the bending and shifting of light by the black hole included, for measuring how fast the hole spins.
field: astrophysics
tags:
- thin disk
- black hole spin
- x-ray spectra
- relativistic effects
- spectral fitting
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Spin estimates from X-ray spectra could be made for every black hole binary in an archive, with the same model and a stated error for each.
target:
- metric: Agreement of the model spectrum with a full ray-traced thin-disk calculation for a grid of spins, inclinations and luminosities, maximum relative error in flux
  goal: ≤ 2 %
- metric: Time to compute one model spectrum, one laptop CPU
  goal: ≤ 0.05 s
- metric: Recovery of the input spin from simulated spectra with known spin, mean absolute error
  goal: ≤ 0.05
compute: Building the table needs a few thousand ray-traced spectra on a CPU node, which takes a day or so. Evaluation runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Near a black hole, the disk of gas that orbits it is heated to high temperature. Its light is bent by the strong gravity and shifted in energy by the motion of the gas. The shape of the observed X-ray spectrum depends on how fast the hole spins, and on the angle at which we see the disk.

Detailed ray-traced models capture these effects but are too slow to fit directly to data. Simpler models are used widely, but they assume approximations that can bias the measured spin. Spin estimates from different models can disagree, and the size of this disagreement is hard to judge.

The problem asks for a fast model that matches a full ray-traced calculation to a stated accuracy. It must recover known spins from simulated data, so that a fit to real data can be trusted within a stated error.

## Why it matters

X-ray astronomers use spin estimates to understand how black holes grew and whether their jets are powered by spin. A fast, well-tested model makes it possible to compare many binaries with one method.

## The benchmark

Status: **needed**.

Reference spectra come from full ray-traced thin-disk calculations on a grid of spins, inclinations and luminosities, using a public ray tracer. A set of parameter values is held back by the benchmark keepers and checked after the model is frozen. Recovery tests use simulated spectra with known spin and report the mean error. The harness times the model on the stated CPU.

## What exists today

Several spectral models for thin disks are used in fitting, and they are fast. Some include relativistic effects, and others use simplified treatments. Published spin estimates from different models often differ by more than their stated errors, and the systematic differences are not fully mapped.

## Where to start

Build a table of ray-traced spectra on a grid of spin, inclination and luminosity, using a public ray tracer. Fit a smooth model to the table, and check it on held-back parameter values. Run recovery tests on simulated spectra with known spin, and record the bias. Package the model for a standard fitting tool, and publish the table and the code.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the accuracy line over part of the grid, and to a recovery test that maps the bias in spin.
