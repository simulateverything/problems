---
id: dislocation-cross-slip-rules-for-ddd
title: Cross-slip rules for dislocation simulations that match atomistic runs
short: Rules that tell a dislocation simulation when and how a dislocation switches to a different slip plane, checked against atomic simulations.
field: mechanics
tags:
- cross-slip
- discrete dislocation dynamics
- screw dislocation
- fcc metals
- mesoscale
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Mesoscale simulations of hardening and strain localization could include cross-slip, which controls much of the strain hardening in fcc metals.
target:
- metric: Cross-slip rate against molecular dynamics with accelerated sampling, at 15 stress-temperature points, mean log error
  goal: ≤ 0.5 decades
- metric: Flow stress of a 1 µm³ aluminium-like volume against reference DDD with the atomistic rule, held-out loading paths, relative error
  goal: ≤ 15 %
- metric: Wall time overhead of the cross-slip rule per DDD time step, one 32-core CPU node
  goal: ≤ 20 % of the baseline DDD cost
compute: Atomistic reference rates need accelerated molecular dynamics on GPUs for several weeks. The mesoscale tests need a CPU cluster for a few days per loading path.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the molecular dynamics and barrier calculations for the atomistic reference rates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In face-centred cubic metals such as aluminium and copper, a screw dislocation can leave its slip plane and move to another one. This is called cross-slip. It creates new arrangements of dislocations, and it is one of the main reasons these metals harden as they are deformed.

Mesoscale codes often leave cross-slip out, or they use a simple probability that does not depend on the local stress or the line geometry. Atomistic studies show that the rate depends strongly on temperature, stress and the character of the line, and that the simple rules miss some of this.

The task is to write a cross-slip rule for discrete dislocation dynamics. It must take the local stress and line state, return a rate, and reproduce atomistic cross-slip rates. It must then improve the flow stress of mesoscale runs on loading paths it did not see in calibration.

## Why it matters

Plasticity researchers use these codes to predict hardening and the size effect in thin films. A cross-slip rule that is tied to atomic behavior makes their predictions less dependent on fitted constants.

## The benchmark

Status: **needed**.

Atomistic reference rates come from accelerated molecular dynamics of screw dislocations in an fcc metal at several stresses and temperatures. Hold out 15 of these points and two loading paths from the calibration of the mesoscale rule. Fix all reference data before calibration.

The harness compares cross-slip rates with the held-out atomistic results, compares flow stress with reference DDD runs, and times the rule on a 32-core CPU node.

## What exists today

Cross-slip has been included in some DDD codes with simple stochastic rules, usually fitted to a single loading condition. Atomistic rates for specific metals have been computed, but few mesoscale codes use them directly. The combined accuracy of atomistic rates and mesoscale flow stress has not been widely tested on new loading paths.

## Where to start

Begin by computing cross-slip barriers for one fcc metal at a few stresses using a saddle-point method. Fit a rate law with stress and temperature dependence and check it against the held-out atomistic points. Then insert the rule into a DDD code with a single screw dislocation and check the cross-slip count. Next test it on a small volume under two loading paths, and compare the flow stress with reference DDD runs that use a fitted rate.

## What counts

A rule that meets all three targets counts as a full solution. Partial credit is given for a rate law that meets the atomistic error target, or for a DDD implementation that meets the flow-stress target on one of the two held-out loading paths.
