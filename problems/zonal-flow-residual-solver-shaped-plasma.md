---
id: zonal-flow-residual-solver-shaped-plasma
title: Fast zonal flow damping calculation for shaped plasmas
short: A quick calculation of how strongly the large, slow flows in a fusion plasma damp the turbulence, for any magnetic shape.
field: plasma
tags:
- zonal flows
- gyrokinetics
- neoclassical
- tokamak
- stellarator
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Designers could see whether a candidate shape lets zonal flows suppress turbulence, before running full simulations.
target:
- metric: Zonal flow residual vs the value from GENE or GS2 on a set of shaped magnetic geometries, relative difference
  goal: ≤ 10 %
- metric: Time per geometry, one 64-core CPU node
  goal: ≤ 10 s
- metric: Agreement of predicted and simulated zonal flow frequency on held-out shapes, relative difference
  goal: ≤ 15 %
compute: CPU time for the calculation, with a small number of reference runs from a gyrokinetic code on a cluster to check the results.
starting_points:
- name: GENE
  url: https://genecode.org
  note: A second reference code for zonal flow studies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Zonal flows are large, slow, sideways flows in a fusion plasma. They can grow out of the turbulence and then shear it apart, which lowers the heat loss. How well they do this depends on the magnetic shape. In a circular tokamak, the theory is well understood. In shaped plasmas and stellarators, the calculation is harder.

The key number is the residual, the fraction of the zonal flow that survives its first oscillation. A small residual means the flow damps quickly and does little. Computing it needs a solve of the gyrokinetic equation for the slow mode across the magnetic field, and the cheap theories often miss the shape effects.

The problem asks for a fast solver for the zonal flow residual and frequency that matches full gyrokinetic results on shaped geometries.

## Why it matters

Stellarator and tokamak design teams use zonal flow damping to judge whether a shape will hold turbulence down. On day one, a team could compare candidate shapes by their residual and drop the ones with poor damping.

## The benchmark

Status: **needed**.

The reference values are the residual and oscillation frequency from GS2 or GENE for a set of shaped geometries, and the test geometries are generated after the solver is frozen. The harness reports the residual error, the frequency error on held-out shapes, and the time per geometry on one 64-core CPU node.

## What exists today

The classic residual formulas are accurate for circular tokamak geometries. For shaped plasmas and stellarators, the general calculation exists in gyrokinetic codes but is costly per geometry. Simple shape corrections are used in some design studies, but their range of validity is not well mapped. A checked, general, fast solver is not established.

## Where to start

Start with the circular tokamak case and reproduce the classic residual. Then add shaping one parameter at a time and compare with the reference code. Check the frequency as well as the residual. Use a simple numerical solve for the slow mode and test how many radial points it needs. Keep a list of geometries where the fast solver disagrees with the reference, and find out why.

## What counts

A solver that meets the residual, frequency and timing targets on the held-out geometries meets the problem. Partial credit goes to a correct solver for tokamak shapes only, or to a solver that matches the residual but not the frequency.
