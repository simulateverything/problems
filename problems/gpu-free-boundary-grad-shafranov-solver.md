---
id: gpu-free-boundary-grad-shafranov-solver
title: GPU free-boundary equilibrium solver for tokamak shapes
short: A fast graphics-chip tool that works out the shape of the magnetic cage around a tokamak plasma, given the coil currents.
field: plasma
tags:
- equilibrium
- grad-shafranov
- tokamak
- gpu
- free boundary
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Coil and shape choices could be screened in bulk, with each equilibrium solved in a fraction of a second.
target:
- metric: Last closed flux surface and plasma boundary vs a reference free-boundary solver, benchmark tokamak cases, mean position difference
  goal: ≤ 1 mm
- metric: Poloidal flux and plasma current profile vs reference, benchmark cases, relative error
  goal: ≤ 0.5 %
- metric: Wall time for one free-boundary solve, one H100 GPU
  goal: ≤ 0.1 s
compute: One GPU for development and timing. Reference solutions come from a CPU-based solver and cost little per case.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak plasma is held in place by magnetic fields from coils outside it. The shape of the plasma, and where its edge sits, follows from the coil currents and the plasma's own current. Computing that shape is the equilibrium problem, and it must be solved before any stability or transport study can start.

The free-boundary version asks for the plasma edge as part of the answer, since the edge changes with the coils. It is a nonlinear elliptic problem. Standard solvers are accurate but are often run one case at a time on a CPU, which is slow when a design study needs thousands of cases.

The problem asks for a GPU free-boundary equilibrium solver that matches a reference solver on benchmark tokamak shapes, and solves a case fast enough for bulk screening.

## Why it matters

Tokamak designers and operators screen coil and shape choices with equilibria before every other calculation. On day one, a team could scan a range of coil currents and keep only the ones that give the target plasma shape.

## The benchmark

Status: **needed**.

The reference is a set of benchmark tokamak equilibria with published boundaries and profiles, from a CPU free-boundary solver. A second set, with different coil currents and shapes, is generated after the solver is frozen and held out. The harness compares the boundaries and flux profiles on both sets, and times one solve on one H100.

## What exists today

Several free-boundary Grad-Shafranov solvers are in routine use, and they agree well on common shapes. Most run on CPUs, one case at a time, and are well checked. GPU versions and bulk screening tools exist in parts, but a checked GPU solver that covers a wide range of shapes is not standard.

## Where to start

Start with a fixed-boundary case and reproduce the flux surfaces. Then add the free boundary with an iterative scheme, and test convergence against the reference. Profile the elliptic solve, since it usually dominates. Check the plasma current and the boundary position on the held-out set, not only the flux. Report any case where the iteration fails to converge, and why.

## What counts

A solver that meets the boundary, flux and timing targets on the held-out set meets the problem. Partial credit goes to a correct fixed-boundary solver, or to a free-boundary solver that matches on the base case only.
