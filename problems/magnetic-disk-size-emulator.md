---
id: magnetic-disk-size-emulator
title: Emulator for the size of disks around protostars with magnetic fields
short: A fast model that predicts how big a protostellar disk grows, given how fast the parent cloud spins and how strong its magnetic field is.
field: astrophysics
tags:
- protostellar disks
- magnetic braking
- emulator
- star formation
- simulation
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Population studies of disks could use a physically calibrated size for every protostar, so that disk-size predictions can be compared with the observed disks in each survey.
target:
- metric: Disk radius versus full magnetised collapse simulations on a held-out set of cloud models, mean log10 error
  goal: ≤ 0.2 dex
- metric: Fraction of held-out models where the disk radius is off by more than a factor of 2
  goal: ≤ 10 %
- metric: Evaluation time per protostar, one CPU core
  goal: ≤ 1 ms
compute: Calibration needs a set of magnetised collapse simulations, each taking days on a GPU or CPU cluster. Fitting is cheap.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A collapsing cloud core spins up as it shrinks. If the gas is threaded by a magnetic field, the field can drag the outer gas and slow its spin, which makes the disk around the protostar smaller. How much the field does this depends on its strength and on how well it is coupled to the gas.

Disk size matters for planet formation and for whether a disk can stay stable. Magnetised collapse simulations capture the braking, but each run is costly, and the result depends on the resistivity of the gas, which is uncertain.

The problem asks for an emulator that predicts disk radius from the rotation and magnetic field of the cloud core, calibrated on magnetised collapse simulations. It must be tested on held-back cloud models and must give a usable estimate for each protostar.

## Why it matters

Planet-formation theorists use disk sizes as the starting point for their models. Observers use the emulator to interpret the sizes of disks they measure in young stellar objects.

## The benchmark

Status: **needed**.

Reference disk radii come from magnetised collapse simulations run with public codes on cloud models that the benchmark keepers hold back, chosen after the emulator is frozen. These models are not used in calibration. The harness reports the log error and the fraction of large errors on that set, and times evaluation on the stated CPU core.

## What exists today

Analytic estimates for disk size in magnetised collapse exist and are used in many papers. Simulations show that the braking depends on the field strength and on the resistivity of the gas, and that the answer can differ by large factors from the simple estimates. Few emulators are tested on blind models, and the dependence on resistivity is rarely included.

## Where to start

Run magnetised collapse simulations over a grid of rotation rate, field strength and resistivity, and record the disk radius. Fit an emulator that depends on the dimensionless braking parameters. Test it on held-back models and compare with the analytic estimates. Report how the resistivity changes the answer. Publish the emulator and the simulation grid.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an emulator that meets the radius line for one range of field strength, and to a documented comparison with the analytic estimates.
