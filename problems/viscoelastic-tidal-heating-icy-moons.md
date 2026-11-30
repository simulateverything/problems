---
id: viscoelastic-tidal-heating-icy-moons
title: Tidal heating in icy moons with realistic rheology
short: A model of how a parent planet's squeezing and stretching warms the inside of an icy moon.
field: earth
tags:
- tidal-heating
- viscoelasticity
- icy-moons
- rheology
- finite-element
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Mission planners could predict which icy moons keep liquid water, and how that heating changes with orbit, before a spacecraft arrives.
target:
- metric: Dissipated tidal power for a uniform Maxwell sphere vs. the analytic solution, relative error
  goal: ≤ 1 %
- metric: Tidal heating for a three-layer moon with temperature-dependent viscosity vs. a higher-resolution reference run, relative error
  goal: ≤ 10 %
- metric: Wall time for one moon model with 10⁶ elements, one 32-core CPU node
  goal: ≤ 2 h
compute: A steady-state viscoelastic calculation for one moon takes minutes on a workstation. Sweeping orbits and rheologies needs a cluster.
starting_points:
- name: Elmer/FEM
  url: https://github.com/ElmerCSC/elmerfem
  note: Open finite-element package that can solve elastic and viscous equations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

As a moon orbits a planet, the planet's pull changes the moon's shape. Each cycle, the rock or ice bends and releases heat. This tidal heating can keep an ocean liquid, and it drives the volcanoes seen on Io. The amount of heating depends strongly on how the material flexes, and that depends on temperature, grain size and stress.

Most models simplify the material to a single viscosity law, and treat the interior as uniform layers. Real icy moons have partly melted layers, temperature-dependent viscosity, and coupling between the heating and the flow it causes. Those effects can change the predicted heating by large factors.

The ask is a solver for tidal heating in layered moons with more realistic rheology. It must reproduce analytic results for simple bodies, and match a finer reference computation for realistic temperature-dependent cases.

## Why it matters

Planetary geophysicists use these heating estimates to decide whether a moon has a liquid ocean and how long it could last. Mission teams use them to choose flyby geometry and to plan measurements of tidal signals.

## The benchmark

Status: **needed**.

Analytic solutions for homogeneous Maxwell spheres give exact dissipation values to check the solver. For realistic cases, a reference computation at much higher resolution, with the same physics, gives the target values. The harness runs a set of layered moon models, with viscosity laws in a hidden set kept by the benchmark keepers, and compares dissipated power and tidal Love numbers. Speed is measured on one 32-core CPU node.

## What exists today

Open finite-element and spectral codes can compute the tidal response of layered bodies, and models with simple viscosity laws are in common use. They reproduce analytic cases well. Coupled models with temperature-dependent rheology and partial melt are harder. Most published studies use simplified coupling, and few are checked against one another on the same problem.

## Where to start

Start with the analytic Maxwell-sphere solution and reproduce its dissipation and Love numbers. Add layers one at a time, and compare each with a finer mesh. Then add temperature-dependent viscosity with a fixed heating profile, and only later couple the heating back into the flow. Run a mesh convergence study at each step, and record the cost per model so that sweeps are planned realistically.

## What counts

The target is met when the solver passes the analytic check and the reference comparison within the listed tolerances, and meets the runtime line. Partial credit goes to the analytic check, and to a correct layered model without the temperature coupling.
