---
id: kmc-vacancy-diffusion-alloys
title: Kinetic Monte Carlo for vacancy-mediated diffusion in alloys
short: A simulation engine that moves vacancies and atoms through a solid alloy over long times, using a table of hop barriers, to predict how fast the alloy diffuses.
field: materials
tags:
- kinetic-monte-carlo
- vacancy-diffusion
- alloys
- diffusion
- rare-events
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Diffusion in a new alloy could be predicted over the time scales of heat treatments, which molecular dynamics alone cannot reach.
target:
- metric: Tracer diffusion coefficient in a binary fcc alloy against measured tracer experiments, at three temperatures, mean relative error
  goal: ≤ 50 %, measured as a factor of 1.5 or better
- metric: Activation energy for diffusion in the same alloy against measured values
  goal: ≤ 0.05 eV
- metric: Wall time for 10⁷ vacancy hops in a 10⁵-site cell, one 64-core CPU node
  goal: ≤ 6 h
compute: CPU time for the simulation, a few hours per temperature. The barrier table needs a few hundred DFT or machine-learned barrier calculations per alloy.
starting_points:
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Provides structure building and barrier setup that feed the barrier table.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Gives molecular dynamics checks on the barrier table at higher temperature.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Atoms in a metal alloy diffuse mostly by hopping into empty sites, one vacancy at a time. Molecular dynamics can follow this only at high temperature and for short times, because the hops are rare at normal temperatures. Kinetic Monte Carlo skips the waiting: it chooses the next hop with a probability set by its barrier, and advances time accordingly. It is fast, but its answer depends on the barrier table and on the correct treatment of correlated hops.

This problem asks for a kinetic Monte Carlo engine that takes a table of hop barriers for a binary fcc alloy and predicts the tracer diffusion coefficient over a range of temperatures. The engine should match measured tracer diffusion for the alloy and give the right activation energy.

The difficulty is that the barriers depend on the local composition, so the engine must look them up for each environment quickly and correctly.

## Why it matters

Metallurgists predicting how fast an alloy homogenises or creeps need diffusion coefficients over long times and wide temperature ranges. On day one they would run the engine for a candidate alloy and check whether the predicted diffusion fits the heat treatment window.

## The benchmark

Status: **needed**.

Measured tracer diffusion coefficients for binary fcc alloys from the literature are used as the reference, at three temperatures for each alloy. Barriers come from published DFT values and fixed settings. A held-out set of two alloys is kept by the benchmark keepers and revealed after the engine is frozen. Reference hardware is one 64-core CPU node.

## What exists today

Kinetic Monte Carlo codes exist for vacancy diffusion and are used with cluster expansions for alloys. Tests are usually made for one alloy, and the link between barrier accuracy and the predicted activation energy is seldom quantified. A benchmarked engine with a held-out alloy set and a measured tracer reference is not yet standard.

## Where to start

Begin with a pure fcc metal, with one vacancy and a single barrier value. Check the diffusion coefficient against measured data. Add the composition dependence of the barriers using a simple cluster expansion. Then run the binary alloy at three temperatures, and compare the activation energy. Test the engine with a larger cell to check finite-size effects before adding the held-out alloy.

## What counts

A solution meets the target if the held-out alloys meet the diffusion and activation energy goals within the time limit. Partial credit goes to an engine that reproduces the pure-metal tracer diffusion within a factor of 1.5, with its binary-alloy barrier table documented.
