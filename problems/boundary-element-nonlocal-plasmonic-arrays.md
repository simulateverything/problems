---
id: boundary-element-nonlocal-plasmonic-arrays
title: Boundary-element solver for large nonlocal plasmonic arrays
short: A fast, surface-based solver for big arrays of metal nanoparticles that keeps the small quantum-scale effects local models miss.
field: photonics
tags:
- boundary-element
- nonlocal-response
- plasmonic-arrays
- fast-multipole
- nanoparticles
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Sensor and metasurface designers could simulate whole arrays with realistic metal response, not single particles with idealised response.
target:
- metric: Extinction peak position of a 10 × 10 gold particle array vs a converged volume solver with a nonlocal metal model
  goal: ≤ 1 nm
- metric: Near-field enhancement in a 1 nm gap dimer vs the same converged reference, relative error
  goal: ≤ 5 %
- metric: Wall time for a 10⁴-particle array, one 64-core CPU node
  goal: ≤ 6 h
compute: Dense or fast-multipole boundary-element solves on a 64-core CPU node, plus a volume reference solver for a few small cases. Development needs a cluster for the largest arrays.
starting_points:
- name: Gmsh
  url: https://gmsh.info
  note: Open mesh generator for the surface meshes a boundary-element code needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metal nanoparticle responds to light as a collective electron wave. Boundary-element methods simplify the problem by solving only on the particle surfaces, which is much cheaper than meshing the whole volume. For a single particle of a few tens of nanometres, the standard local model is often good enough.

When two particles come within a few nanometres, the electrons feel each other in a nonlocal way. Local surface models miss this and predict resonances that are too sharp and in the wrong place. Nonlocal boundary-element formulations exist, but they are harder to set up and cost more to solve.

Arrays make the problem bigger still. A metasurface or sensor may contain thousands of particles, and the dense matrices of a naive solver grow too fast. Fast multipole or hierarchical-matrix methods can keep the cost manageable.

The task is a boundary-element solver for large arrays with a nonlocal metal response. It must match a converged volume solver on small arrays and gap dimers, and it must handle large arrays on one CPU node.

## Why it matters

Groups designing plasmonic sensors, metasurfaces and surface-enhanced spectroscopy would use this on day one to check whether a planned array's collective resonance shifts when particle gaps shrink to a few nanometres.

## The benchmark

Status: **needed**.

Reference data come from a converged volume solver with a nonlocal dielectric model, run on 10 × 10 arrays and gap dimers. The benchmark keeper generates these cases after the code is frozen. Larger arrays are checked against the solver's own refinement and against a fresh set of unseen arrays compared with the reference code. The harness reports peak shift, gap enhancement error and runtime on the stated 64-core node.

## What exists today

Local boundary-element codes for plasmonics are mature and handle arrays of simple particles well. Nonlocal extensions exist for single particles and small dimers, but few open tools run nonlocal boundary-element solves on large arrays. Volume methods are accurate at small gaps but use much more memory. The gap between these two routes is the open problem.

## Where to start

Begin with a local boundary-element solver for one sphere, checked against Mie theory. Add a nonlocal correction as an extra boundary integral term, then test a dimer against a volume solver. Only after that add a hierarchical-matrix or fast multipole method for arrays. Use Gmsh for the surface meshes. Measure cost per particle at 100, 1000 and 10 000 particles to see whether the scaling holds.

## What counts

Meets the target if all three lines pass on the unseen arrays. Partial credit for a correct nonlocal dimer solver, or for a fast local array solver that matches reference peak positions when gaps are above a few nanometres.
