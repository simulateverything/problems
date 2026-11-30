---
id: gaussian-process-cross-section-interpolation
title: Gaussian-process interpolation of cross sections with covariance
short: A method that fills in cross sections between measured energies, with a stated uncertainty that grows where data are missing.
field: nuclear
tags:
- gaussian-process
- interpolation
- covariance
- nuclear-data
- uncertainty
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Energy grids in libraries could be built from measured data with honest uncertainties between points, which makes processing and comparison more reliable.
target:
- metric: Interpolated cross sections vs. held-out measurements at energies between the data points, neutron-induced reactions up to 20 MeV
  goal: Within stated uncertainty for ≥ 90% of points
- metric: Time to produce the interpolated curve and covariance for one channel on a fine grid, one laptop CPU
  goal: ≤ 2 min
- metric: 'Test: the covariance is positive semi-definite and reduces to the data uncertainties at measured energies'
  goal: Pass
compute: 'Light: a matrix factorization for each channel, on a laptop CPU. Needs measured data with uncertainties.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Measured cross sections are given at discrete energies, and users often need values between them. Simple linear interpolation ignores the uncertainty between points and the way neighbouring values are correlated. A Gaussian-process model gives a smooth curve, a covariance, and a way to say how uncertain the curve is where no data exist. Such models are standard in other fields, but they are seldom applied to nuclear cross sections. The problem asks for an interpolation tool that uses the measured data with their uncertainties, produces a curve with a covariance on any grid, and passes held-out checks between the measured energies.

## Why it matters

Nuclear data users who need cross sections on a particular grid would use the tool to build their inputs and to see where the data are thin. On day one, a user supplies measured data for one channel and gets a curve on the energy grid they need, with its uncertainty.

## The benchmark

Status: **needed**.

Reference data are measured neutron cross sections for a set of channels, split into a set used for fitting and held-out measurements at intermediate energies, chosen by the benchmark keepers after the freeze. The benchmark fixes the kernel and its settings before the freeze. The harness reports the coverage of the held-out points, the covariance checks, and the run time on one laptop CPU.

## What exists today

Interpolation in energy is usually done linearly or by spline on evaluated grids, and the uncertainty between points is rarely stated. Gaussian-process methods appear in some nuclear data studies for fitting, but not as standard tools for interpolation with covariance. Their results depend on the kernel choice, which must be tested.

## Where to start

Take one channel with dense measured data, and fit a Gaussian-process model with a standard kernel. Hold out some measurements, and check whether the predictions and their uncertainties cover them. Compare with linear interpolation. Tune the kernel length scale on a training part, and test the coverage on the rest. Write the tool so that it reads a plain table and writes the curve with its covariance.

## What counts

The target is met when at least 90% of held-out points fall within the stated uncertainty, the covariance checks pass, and a channel is quick to process. Partial credit goes to a correct interpolation for one channel with the kernel documented.
