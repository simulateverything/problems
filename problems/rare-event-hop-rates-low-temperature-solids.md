---
id: rare-event-hop-rates-low-temperature-solids
title: Hop rates at low temperature from rare-event sampling in solids
short: A way to estimate how often atoms hop in a solid at temperatures where such hops are too rare for ordinary molecular dynamics to see.
field: materials
tags:
- rare-events
- transition-state-theory
- hop-rates
- accelerated-dynamics
- solids
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Atomic motion in solids at service temperature, such as in a cold battery or a cooled structural part, could be predicted without relying on extrapolation from high temperature.
target:
- metric: Hop rate at 400 K for a vacancy in a metal, against values from long, high-temperature runs extrapolated in the Arrhenius sense, relative error
  goal: ≤ 30 %
- metric: 'Pass/fail: method reproduces known barriers for 20 hops from reference nudged elastic band calculations within 0.05 eV'
  goal: Pass
- metric: Wall time to estimate hop rates at one temperature for one defect in a 10⁴-atom cell, one H100 GPU with a machine-learned potential
  goal: ≤ 48 h
compute: GPU time for long sampling runs at several temperatures, with a machine-learned potential. Reference barriers come from DFT at a few dozen hops.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the molecular dynamics that the rare-event methods build on.
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Provides the nudged elastic band tools for reference barriers.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At room or cold temperatures, an atom in a solid may hop only once every few seconds or once every few hours. Ordinary molecular dynamics cannot see such rare events, and running it at high temperature and extrapolating assumes that the mechanism does not change. Rare-event methods instead drive the system towards the hop and compute its rate directly, but they need many calculations.

This problem asks for a method that estimates hop rates at a low temperature for vacancies or interstitials in a metal, using a machine-learned potential and rare-event sampling. It should reproduce reference barriers, and give hop rates at 400 K that agree with long, high-temperature runs within the stated error.

The difficulty is cost. Each rate needs many trial trajectories, and an error in the barrier shows up as a large error in the rate.

## Why it matters

Designers of solid electrolytes and cold-service alloys need rates at operating temperature, where simple extrapolation is not trusted. On day one they would estimate the hop rate of a defect at service temperature and decide whether a material's transport is acceptable.

## The benchmark

Status: **needed**.

Reference barriers come from DFT nudged elastic band calculations for 20 hops, with fixed settings. Hop rates at 400 K are compared with long molecular dynamics runs at high temperature, extrapolated with the Arrhenius form. A held-out set of defects is kept by the benchmark keepers and revealed after the method is frozen. Reference hardware is one H100 GPU.

## What exists today

Transition-state theory with nudged elastic band barriers is the standard, and accelerated molecular dynamics methods have been used for surface and bulk hops. Few studies test them against independent references at low temperature, and computational cost limits systematic checks. A benchmarked rare-event method for solids with held-out defects is not yet established.

## Where to start

Begin with one vacancy hop in a simple metal, with a barrier from nudged elastic band. Check the transition-state theory rate against a high-temperature molecular dynamics run. Then add a rare-event method that accelerates the dynamics, and compare the rate at 400 K. Measure the cost per rate, and tune the method to reach the error goal at the lowest cost.

## What counts

A solution meets the target if the held-out rate error and the barrier test pass within the time limit. Partial credit goes to a method that meets the barrier test and gives rates within 30 % for one defect.
