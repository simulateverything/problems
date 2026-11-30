---
id: adaptive-velocity-grid-eulerian-gyrokinetics
title: Adaptive velocity grid for Eulerian gyrokinetic simulation
short: A way to put the simulation's velocity grid points where the particles actually are, so fewer points give the same fusion turbulence answer.
field: plasma
tags:
- gyrokinetics
- eulerian
- adaptive mesh
- velocity space
- numerical method
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Eulerian turbulence codes could fit on smaller machines or resolve finer features in the same memory.
target:
- metric: Ion and electron heat fluxes vs the uniform-grid reference code on the Cyclone base case, relative difference
  goal: ≤ 5 %
- metric: Number of velocity grid points needed for that accuracy, vs the uniform grid
  goal: ≤ 1/3 of the uniform grid count
- metric: Wall time for one nonlinear case to steady state, one H100 GPU
  goal: ≤ 1/2 of the uniform-grid run on the same GPU
compute: A few hundred GPU-hours for development and validation, plus reference runs from a uniform-grid code on a cluster.
starting_points:
- name: GENE
  url: https://genecode.org
  note: Uses a uniform velocity grid. Provides the reference for accuracy and grid count.
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: GPU-native code whose velocity-space layout is a useful starting point.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Eulerian gyrokinetic codes track the particle distribution on a fixed grid in position and velocity. Most of the grid is spent on velocities where the distribution is nearly zero, because the grid is uniform. The turbulence lives in a narrower band of energies and speeds, and only there does the grid need to be fine.

An adaptive grid moves or refines its points toward that band. The difficulty is that the adaptation must not create spurious heat flux or break the conservation laws that the uniform code keeps by design. Errors that look small in one channel can grow in another.

The problem asks for an adaptive velocity grid that keeps the heat fluxes correct and cuts the number of points, measured against a uniform-grid reference.

## Why it matters

Plasma theorists and code developers pay for every velocity point in memory and time. On day one, a group could run a larger scan on the same GPUs, or resolve a sharper feature in a single case.

## The benchmark

Status: **needed**.

The reference is the uniform-grid result on the Cyclone base case and on a set of shaped cases. The shaped cases are generated after the grid method is frozen and are held out. The harness compares ion and electron heat fluxes, counts the velocity points at the target accuracy, and times one nonlinear run on one H100.

Conservation is tested by checking the particle and energy balance in each run, against the reference.

## What exists today

Uniform-grid Eulerian codes are the standard and are well checked. Some adaptive-grid work exists in other kinetic fields, but it has not been widely applied to gyrokinetic turbulence. The main risk is that the adaptation changes the conservation properties of the scheme. The gain in grid count depends strongly on the plasma settings, and that gain has not been mapped across the usual parameter range.

## Where to start

Start with the linear problem and check that an adaptive grid gives the same growth rates with fewer points. Then move to the nonlinear base case. Track the energy and particle balance at each step, since errors there show up first. Try a simple rule for moving points, based on the local distribution, before anything complicated. Report the grid count and the accuracy for each rule you tried.

## What counts

A grid method that meets the heat-flux, grid-count and timing targets on the held-out cases meets the problem. Partial credit goes to a grid that matches the linear growth rates with fewer points, or to a nonlinear run that conserves energy but is not yet faster than the uniform grid.
