---
id: locking-free-shell-large-rotation
title: A locking-free shell element for large rotations
short: A shell element for finite element codes that stays accurate when a thin structure bends and turns a long way, without becoming artificially stiff.
field: mechanics
tags:
- shell-elements
- locking
- large-rotations
- finite-elements
- verification
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Analysts could model thin roofs, pressure vessels and car body panels through large deformations without hand-tuning the mesh to avoid false stiffness.
target:
- metric: Vertical displacement at the free edge of the Scordelis-Lo roof, against the published reference value
  goal: Within 1 %
- metric: Radial displacement under point loads on a pinched cylinder with large rotations, against the published reference solution
  goal: Within 2 %
- metric: Wall time for a 1 million unknown shell model, one 16-core CPU node
  goal: ≤ 10 min
compute: A single workstation. Each benchmark runs in seconds to minutes. The work is in the element formulation and in careful testing, not in computing power.
starting_points:
- name: Elmer FEM
  url: https://www.elmerfem.org
  note: An open multiphysics finite element code that can serve as a platform for testing a new shell element.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A thin shell, such as a roof or a pressure vessel wall, is modeled by a mesh of shell elements. Many older elements become too stiff when the mesh is coarse or the shell is thin. This artificial stiffness, called locking, makes the predicted displacements too small. Analysts often refine the mesh far beyond what the physics needs to hide the problem.

The problem grows when the structure undergoes large rotations, because the geometry changes during the solve and the element must follow it. A formulation that avoids locking while handling large rotations is well known in principle, but building a robust version and checking it on standard tests is detailed work.

The ask is a shell element that avoids locking, handles large rotations, passes the standard shell benchmarks, and runs at a speed that makes coarse meshes practical.

## Why it matters

Mechanical analysts who design pressure equipment, thin roofs and vehicle panels would use it on day one. They would build a coarse model, trust its displacements, and reduce the number of elements they need for a design check.

## The benchmark

Status: **needed**.

Reference values come from the published solutions of the Scordelis-Lo roof and the pinched cylinder problem, which are standard in shell verification. The harness runs each benchmark on a set of meshes, and reports the error at the reference point. Fresh shell problems with large rotations are generated after the code is frozen and compared with a trusted reference code. Timing is measured on one 16-core CPU node.

## What exists today

Several shell elements in open and commercial codes avoid locking on the standard benchmarks. Their behavior on coarse meshes and very large rotations varies, and not all are documented against the same reference set. The open gap is a clearly documented element that passes the full benchmark set and is tested on fresh large-rotation problems.

## Where to start

Start from a shell formulation with the drilling degree of freedom and a reduced integration scheme, in a small code you can read. Test it first on flat plates and cylinders, then on the Scordelis-Lo roof. Add the large-rotation update and check that it reproduces the reference values on coarse meshes. Compare the number of elements needed for a given accuracy with a standard shell element in the same code.

## What counts

Meeting the target needs the Scordelis-Lo line, the pinched cylinder line and the timing line together. Partial credit goes to an element that passes the flat benchmarks and to one that matches the pinched cylinder reference within 5 %.
