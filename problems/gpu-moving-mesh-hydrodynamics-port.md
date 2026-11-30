---
id: gpu-moving-mesh-hydrodynamics-port
title: A GPU port of a moving-mesh hydrodynamics solver
short: A faithful GPU version of a fluid solver that moves its mesh with the gas, checked against the original code on standard shock tests.
field: cosmology
tags:
- hydrodynamics
- moving-mesh
- gpu
- shock
- gas-dynamics
difficulty: 46
benchmark: needed
status: open
reviewed: false
unlocks: Gas dynamics in large boxes could run on GPUs at a lower cost, so gas physics stops being the slowest part of a simulation.
target:
- metric: Shock radius in the Sedov blast wave test vs the analytic solution, one 64-core CPU node
  goal: ≤ 1%
- metric: Total energy drift over 1000 steps on the Sedov test, vs the CPU code on the same input
  goal: ≤ 10⁻⁶ relative
- metric: Time for one hydrodynamics step with 10⁷ cells, one H100 GPU
  goal: ≤ 1 s
compute: A GPU for development and speed tests. The CPU reference is cheap by comparison.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Moving-mesh codes build a mesh of cells that follows the gas as it flows. This keeps the cells roughly the same size and shape, which gives accurate results for galaxy formation. The mesh must be rebuilt often, and that work is hard to spread across a GPU.

A GPU port has to keep the exact rules for the mesh and for the fluxes between cells. Small changes in the order of operations can change the answer near shocks. Even when the port is correct, it can be slow if the mesh rebuild stays on the CPU.

The ask: a GPU version of a moving-mesh hydrodynamics solver that matches the original on standard shock tests and runs one step on 10⁷ cells in about a second on one H100 GPU.

## Why it matters

Teams running gas-rich galaxy simulations spend much of their time in the hydrodynamics. On day one, a group would run a set of zoomed galaxies with this solver and compare their gas properties with the CPU results.

## The benchmark

Status: **needed**.

The reference is the original CPU code run on the same inputs. Standard tests include the Sedov blast wave and other published shock problems, with analytic solutions for the check. Test inputs are fixed after the port is frozen. The harness reports the shock radius error, the energy drift over 1000 steps, and the time per step for 10⁷ cells on one H100 GPU.

## What exists today

Moving-mesh codes are used for galaxy formation on CPU clusters, and their accuracy is well studied for standard tests. GPU ports of other gas solvers exist, but moving-mesh ports are less common because of the mesh rebuild. Speed numbers are often reported for one configuration, and the energy budget is not always tested on the same tests as the CPU code.

## Where to start

Begin with the Sedov test on the CPU code and record the shock radius and energy over time. Port the flux calculation to the GPU first, and compare it with the CPU result cell by cell. Then port the mesh rebuild, which is harder. Check the energy drift at each stage. Measure the time per step on one GPU and find which kernels take the most time.

## What counts

A solution meets the target when the shock radius, energy drift and speed lines are all met. Partial credit goes to a port that meets the shock and energy lines on the GPU but misses the speed line, or one that meets the speed line for a simpler mesh.
