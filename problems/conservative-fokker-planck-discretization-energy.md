---
id: conservative-fokker-planck-discretization-energy
title: Energy-conserving discretization of the Fokker-Planck equation
short: A way to discretize the collision equation for plasma speeds so the total energy is conserved exactly, even on coarse grids.
field: plasma
tags:
- fokker-planck
- discretization
- conservation
- numerical method
- kinetic
difficulty: 36
benchmark: needed
status: open
reviewed: false
unlocks: Long kinetic runs could be trusted for energy balance, without a check on every step against a finer grid.
target:
- metric: Energy error after a long relaxation run on a coarse grid, relative
  goal: ≤ 10⁻⁶
- metric: Relaxation rate of the distribution vs a converged reference, coarse benchmark grid, relative error
  goal: ≤ 2 %
- metric: Wall time for a full relaxation run on the coarse grid, one 64-core CPU node
  goal: ≤ 1 min
compute: A 64-core CPU node for development and timing. Converged reference solutions come from a fine grid on a workstation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Fokker-Planck equation describes how collisions reshape the distribution of particle speeds. Its solution must keep the total energy and particle number fixed, and the discretized version on a grid often loses a little energy at each step. Over a long run, the loss adds up and can change the answer.

The fix is to build the discrete operator so that its conservation holds exactly, not just in the limit of a fine grid. That is a property of the discretization, and it must be kept when the operator is combined with the time stepping. Coarse grids are where the problem is worst, and they are what a fast code needs.

The problem asks for a discretization of the Fokker-Planck operator that conserves energy to a tight tolerance on coarse grids, and that matches a converged reference on the relaxation rate.

## Why it matters

Kinetic code developers rely on energy balance to trust a long run. On day one, a group could run a relaxation problem on a coarse grid and trust its energy budget, instead of refining the grid until the drift is small.

## The benchmark

Status: **needed**.

The reference is a converged fine-grid solution of benchmark relaxation problems, with the relaxation rates. A second set of initial distributions and coarse grids is generated after the discretization is frozen and held out. The harness checks the energy error over long runs on that set and compares relaxation rates, and times one run on one 64-core node.

## What exists today

Energy-conserving discretizations of the Fokker-Planck equation are known in the literature and used in some codes. They conserve energy exactly for many operator forms, and their accuracy on coarse grids depends on the choice of grid and time stepping. Checks across many operator forms and grid types are limited.

## Where to start

Start with a single relaxation problem on a uniform grid, and check the energy error after one step. Then add the time stepping and check the energy over a long run. Test a few grid types and report which keep the error lowest. Compare the relaxation rate against the fine-grid reference. Report the grid sizes at which the conservation holds, and the cost of the scheme.

## What counts

A discretization that meets the energy, rate and timing targets on the held-out grids meets the problem. Partial credit goes to a scheme that conserves energy on a single grid type, or one that matches the rate but drifts in energy over a long run.
