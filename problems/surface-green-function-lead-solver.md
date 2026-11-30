---
id: surface-green-function-lead-solver
title: Fast solver for lead surface Green's functions in device transport
short: A small, fast routine that describes the metal or semiconductor leads attached to a device, so that the device itself can be simulated accurately.
field: electronics
tags:
- surface-green-function
- leads
- quantum-transport
- numerical-method
- gpu
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Every transport calculation could start from a fast and trusted lead description, instead of a slow or fragile one.
target:
- metric: Surface Green's function versus a converged reference (maximum relative error) across 200 tight-binding leads with energies inside and near the band edges
  goal: ≤ 10⁻⁶
- metric: Wall time for 10⁴ energy points for a lead with 400 orbitals, one 16-core CPU node
  goal: ≤ 1 min
- metric: 'Pass/fail: the routine returns a clear error when the energy lies too close to a band edge for convergence, rather than a wrong value'
  goal: Pass
compute: Minutes of CPU time for a full set of energies. This is a small, well-defined numerical task.
starting_points:
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A transport package whose lead handling can serve as a reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Every transport simulation needs leads, which are the semi-infinite regions where electrons enter and leave the device. The leads are not simulated in full. Instead, a surface Green's function summarises their effect on the device at each energy. Computing this function is a standard numerical task, but it converges slowly near band edges and can fail silently when the energy is close to a band.

This problem asks for a robust routine that computes the surface Green's function for tight-binding and Wannier leads. It should converge quickly across the energy range, detect cases where the iteration is unreliable, and return an error in those cases rather than a wrong answer. It should also run efficiently on a GPU when many energies are needed.

The method is classical, with an iterative decimation scheme at its core. The difficulty is reliability: many transport codes have been caught by a lead that quietly gives the wrong result near a band edge.

## Why it matters

Every device transport calculation depends on lead Green's functions. A trusted routine saves users from hunting for lead artefacts that look like physics.

## The benchmark

Status: **needed**.

Reference values come from a dense, converged calculation on 200 tight-binding leads, including energies inside the bands, in the gaps and close to band edges. Half the leads are used during development, and the other half are generated after the code is frozen, with new hopping ranges.

The harness reports the maximum relative error across all energies and leads, the number of energies flagged as unreliable, and the wall time for 10⁴ energies on one 16-core CPU node.

## What exists today

Iterative decimation methods for surface Green's functions are standard, and are built into most open transport packages. They are accurate in the bulk of the bands, but their convergence slows near band edges, and not all packages flag the failure. Few tools report a reliability estimate with each value.

## Where to start

Begin with the standard decimation iteration, and test it on a one-dimensional chain whose surface Green's function is known in closed form. Add a convergence check based on the change between iterations, and return a flag when it fails. Then test near band edges and in gaps. Finally, batch the energies on the GPU and compare timing with a CPU baseline.

## What counts

A routine that meets the accuracy, runtime and error-flagging lines earns full credit. Partial credit goes to an accurate routine that does not flag edge cases, and to a correct GPU version that is slower than the target.
