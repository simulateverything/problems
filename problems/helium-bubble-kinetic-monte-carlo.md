---
id: helium-bubble-kinetic-monte-carlo
title: Kinetic Monte Carlo model of helium bubbles in tungsten
short: A simulation of how helium gathers into bubbles inside tungsten walls, which roughens the surface and shortens the wall life.
field: plasma
tags:
- helium
- tungsten
- kinetic monte carlo
- bubble growth
- plasma-facing materials
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Wall materials could be ranked by how they hold helium, so wall choices are based on simulated bubble growth.
target:
- metric: Bubble density and mean size after a fixed helium dose, vs published transmission electron microscopy data
  goal: Within 30%
- metric: Bubble size distribution vs a reference molecular dynamics result on held-out conditions
  goal: Within 20%
- metric: Wall time for one dose-to-equilibrium run, one 32-core CPU node
  goal: ≤ 24 hours
compute: A kinetic Monte Carlo run follows many thousands of bubbles over many events, and one dose takes hours to days on a CPU node.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Molecular dynamics engine that can supply the barrier and binding values for a kinetic model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Helium from the plasma gets into tungsten walls and gathers into small bubbles. As the bubbles grow, they swell and roughen the surface, and they can trap hydrogen fuel. Over time this can change how the wall erodes and how it holds fuel, which matters for long-lived machines.

The bubbles form through many jumps of single helium atoms and small clusters, each with a rate set by atomic-scale energies. Molecular dynamics gives the rates for single events, but the bubble growth needs millions of events, which is beyond direct simulation.

This problem asks for a kinetic Monte Carlo model that grows helium bubbles in tungsten from atomic-scale rates. It must match measured bubble densities and sizes, and match molecular dynamics for the size distribution under held-out conditions.

## Why it matters

Materials teams working on tungsten walls need to know how helium changes the surface over a campaign. On day one, a team would run the model for a candidate tungsten grade and compare its bubble density to the microscopy data from a previous test.

## The benchmark

Status: **needed**.

Reference data are bubble densities and sizes from published electron microscopy after known helium doses, and size distributions from molecular dynamics on a public set of conditions. A held-out set of doses and temperatures is generated with a fixed seed after the model is frozen, and each is checked against a molecular dynamics result. Microscopy data are used only as a final check.

The harness reports density error, size error and wall time on one 32-core CPU node.

## What exists today

Kinetic Monte Carlo and rate-theory codes for helium in tungsten exist and capture the bubble trend. Their rates often come from a few molecular dynamics results, and their error bars are wide. Honest status: the models reproduce the trend, but quantitative bubble sizes across conditions are not reliable yet.

## Where to start

Set up a lattice model with helium and vacancy populations, and take binding and migration energies from published molecular dynamics. Check the rate rules on a single bubble, then run a dose sequence. Calibrate the remaining constants on a published dataset, and test at held-out doses and temperatures. Report which rates control the bubble size.

## What counts

A model that meets the density and size targets on held-out conditions, and completes one dose run in a day on one node, meets the goal. Partial credit goes to a model that matches the trend across temperatures without the absolute sizes.
