---
id: emulator-star-formation-rate-clouds
title: Emulator for star formation rates in turbulent molecular clouds
short: A fast model that predicts how quickly a cloud turns its gas into stars, from its mass, turbulence and magnetic field, for use inside galaxy simulations.
field: astrophysics
tags:
- star formation rate
- molecular clouds
- turbulence
- emulator
- galaxy simulations
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy simulations could use a physically calibrated star formation rule for each cloud, instead of a single efficiency set by hand.
target:
- metric: Star formation efficiency per free-fall time versus turbulent cloud simulations on a held-out set of cloud models, mean absolute error
  goal: ≤ 0.01
- metric: Fraction of held-out cloud models with error above 0.03 in efficiency
  goal: ≤ 5 %
- metric: Evaluation time per cloud, one CPU core
  goal: ≤ 10 µs
compute: Calibration needs a set of turbulent cloud simulations with star formation, each taking days on a GPU or CPU cluster, and a few GPU-hours of fitting.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars form only in the densest parts of molecular clouds, and only a small fraction of the gas turns into stars in each free-fall time. Turbulence, magnetic fields and feedback from young stars all shape how fast the gas is converted. Galaxy simulations cannot resolve this, so they need a rule for the star formation rate.

The rule is usually a single efficiency, set by hand to match galaxy-scale observations. Detailed cloud simulations show that the efficiency depends on the cloud's properties, but they are too costly to run inside a galaxy model.

The problem asks for an emulator that predicts the star formation efficiency of a cloud from its properties, calibrated on detailed cloud simulations. It must be tested on cloud models it has not seen, and it must be usable inside a galaxy code.

## Why it matters

Galaxy modellers need a physically grounded star formation rule to predict how galaxies grow and quench. Cloud theorists use the same rule to link their simulations to galaxy-scale observations.

## The benchmark

Status: **needed**.

Reference efficiencies come from turbulent cloud simulations with star formation run with a public code. The benchmark keepers hold back a set of cloud models, chosen after the emulator is frozen, that are not used in calibration. The harness reports the efficiency error and the fraction of large errors on that set, and times evaluation on the stated CPU core.

## What exists today

Galaxy simulations often use a fixed efficiency per free-fall time, tuned to match observed star formation rates. Cloud simulations show that the efficiency depends on turbulence and magnetic field strength, and several analytic models of this dependence exist. Few are tested on blind cloud models, and their range of validity is not always stated.

## Where to start

Run turbulent cloud simulations over a grid of mass, turbulence strength and magnetic field strength, and measure the star formation efficiency in each. Fit a smooth emulator in those inputs, and check it on held-back models. Compare it with the analytic models in use. Insert the rule into a simple galaxy model and report the changes. Publish the emulator and the cloud runs.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an emulator that meets the efficiency line over one range of turbulence, and to a documented comparison with the analytic models.
