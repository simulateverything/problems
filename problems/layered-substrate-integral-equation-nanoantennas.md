---
id: layered-substrate-integral-equation-nanoantennas
title: Integral-equation solver for nanoantennas on layered substrates
short: A solver for tiny antennas on stacked thin films that avoids meshing the empty space around them.
field: photonics
tags:
- integral-equation
- layered-media
- green-function
- nanoantennas
- substrates
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Designers of antennas on real chip and sensor stacks could model the whole device, substrate included, without a large volume mesh.
target:
- metric: Scattering cross-section of a gold nanoantenna on a three-layer substrate vs a volume FEM reference, worst relative error
  goal: ≤ 3 %
- metric: Reflectance of the substrate stack alone vs an analytic transfer-matrix result, absolute error
  goal: ≤ 0.1 %
- metric: Wall time for a 20-antenna cluster on a 2 µm × 2 µm stack, one 64-core CPU node
  goal: ≤ 4 h
compute: A 64-core CPU node. Evaluating the layered Green's function is the expensive step and needs careful numerics, plus a volume FEM reference for checking.
starting_points:
- name: MFEM
  url: https://github.com/mfem/mfem
  note: Open finite element library suitable for the volume reference solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A nanoantenna rarely sits in empty space. It usually lies on a glass or silicon substrate, often with thin films stacked beneath it. The films shift the antenna's resonance and change how strongly it scatters.

A standard full-wave volume simulation must mesh the substrate as well as the antenna. For thick or many-layered stacks, the mesh becomes very large. Surface-integral methods avoid this by meshing only the metal surfaces. They need a layered Green's function, which describes how a point source radiates through the stack.

That function is hard to evaluate. Its integrals are slow to converge and nearly singular close to the source and the interfaces. Metals add loss, which makes the numerics harder again.

The task is a surface-integral solver that uses a general multilayer Green's function, fast enough for many nanoscale pieces on a stack. It must match a volume reference on antennas and reproduce exact results for the bare stack.

## Why it matters

Teams building antennas, sensors and emitters on chip stacks would use this on day one to predict how the substrate shifts resonances. That tells them whether a film thickness needs to change before they fabricate.

## The benchmark

Status: **needed**.

The bare substrate stack is checked against an analytic transfer-matrix calculation. Antenna-on-substrate cases are compared against a volume finite element reference. The benchmark keeper generates 20 geometries after the code is frozen, including one lossy film. The harness reports cross-section error and runtime on the 64-core node.

## What exists today

Layered Green's function codes exist for planar structures and simple shapes, and some commercial suites handle antennas on substrates well. Open surface-integral codes often treat only free space or a single interface. Volume FEM handles any stack, but its mesh grows with substrate thickness. Few open tools combine a general multilayer Green's function with fast solves for many nanoscale pieces.

## Where to start

Start with a single interface and a dipole source, checked against the Sommerfeld integral. Extend to a multilayer stack using a recursive reflection formula, and test it on the bare stack. Add a surface mesh of a gold particle with a method-of-moments solve. Compare against the volume reference for each geometry. Spend most of the effort on the near-field evaluation of the Green's function, where the integrals are singular.

## What counts

Meets the target when all three lines pass on the unseen geometries. Partial credit for an exact bare-stack solver, or for a correct single-antenna solve on a stack even when cluster runtime is over budget.
