---
id: ab-initio-electron-heating-sgr-a
title: Ab initio electron heating model for the hot gas near Sgr A*
short: A physics-based model of how the hot gas around the Milky Way's central black hole heats its electrons, which sets the light we see from it.
field: astrophysics
tags:
- electron heating
- plasma physics
- sgr a*
- kinetic simulations
- accretion
difficulty: 92
benchmark: needed
status: open
reviewed: false
unlocks: Models of the Milky Way's central black hole could predict its light from first principles, instead of adjusting the electron temperature by hand to match each image.
target:
- metric: Electron temperature in a standard turbulence test versus a fully kinetic plasma simulation, relative error
  goal: ≤ 20 %
- metric: Predicted spectrum of the accretion flow versus observed submillimetre and infrared data, goodness of fit with a fixed set of physical inputs
  goal: reduced χ² ≤ 2
- metric: Wall time for one accretion-flow model with the heating prescription, one H100 GPU
  goal: ≤ 48 hours
compute: A kinetic plasma simulation needs weeks on a GPU cluster. A usable heating prescription must be calibrated across many such runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The gas near the Milky Way's central black hole is extremely hot, but its electrons and ions are not necessarily at the same temperature. The electrons emit most of the light we see, and their temperature depends on how turbulence and magnetic reconnection heat them. This process happens at scales far smaller than the flow itself.

Fluid simulations must assume a rule for how the electrons are heated, and the answer changes the predicted spectrum by large factors. Kinetic simulations can resolve the heating, but they are too small and too expensive to cover the full accretion flow.

The problem asks for a heating prescription, calibrated against kinetic simulations, that can be used in a full accretion-flow model. The result must reproduce the observed spectrum with a fixed set of physical inputs, and must not be tuned to each new observation.

## Why it matters

Black hole imagers use these models to interpret horizon-scale images and to predict what the next observations will show. The same prescription is needed for any model of hot accretion flows.

## The benchmark

Status: **needed**.

Reference data are fully kinetic plasma simulations of turbulence and reconnection run with public codes, and observed spectra of the central source. Kinetic runs at conditions chosen after the prescription is frozen are held back by the benchmark keepers as a test set. The harness compares electron temperatures on that set and checks the predicted spectrum against observations that were not used in calibration.

## What exists today

Fluid models with simple electron-heating rules reproduce some features of the observed light, but the choice of rule strongly affects the result. Kinetic simulations have shown how heating depends on plasma conditions, but they cover small regions and short times. No prescription is widely accepted as predicting the observed spectrum from first principles.

## Where to start

Run kinetic simulations of turbulence and reconnection over a grid of plasma conditions, and measure the electron heating fraction. Fit a prescription that depends on local plasma quantities and check it on held-back kinetic runs. Insert it into a full accretion-flow model and compare the predicted spectrum with observations. Test whether the fit holds when the physical inputs are fixed. Publish the prescription and the calibration runs.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a prescription that meets the kinetic-comparison line on a subset of plasma conditions, and to a documented comparison with observations that identifies where the model fails.
