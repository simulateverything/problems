---
id: quasinormal-mode-solver-leaky-resonators
title: Quasinormal-mode solver for leaky nanoresonators
short: A solver for the natural ringing frequencies of open nanoresonators, which leak light and lose energy over time.
field: photonics
tags:
- quasinormal-modes
- eigenvalue
- open-resonators
- nanophotonics
- perfectly-matched-layer
difficulty: 76
benchmark: needed
status: open
reviewed: false
unlocks: Designers could predict how long a nanoresonator holds light and which mode it uses, from a few computed frequencies instead of a long spectral sweep.
target:
- metric: Complex eigenfrequency of a dielectric sphere vs exact Mie theory, relative error on the real and on the imaginary part
  goal: ≤ 0.1 % real, ≤ 1 % imaginary
- metric: Complex eigenfrequencies of the 5 lowest modes of a silicon nanodisk vs a converged FEM reference, relative error
  goal: ≤ 1 % real, ≤ 5 % imaginary
- metric: Wall time to find the 10 lowest modes of a 3D nanoresonator, one 32-core CPU node
  goal: ≤ 2 h
compute: A 32-core CPU node. Reference runs use FEM or FDTD with absorbing boundaries, and the benchmark keeper generates them.
starting_points:
- name: MFEM
  url: https://github.com/mfem/mfem
  note: Finite element library with the complex-valued solvers and perfectly matched layers a QNM code needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A small resonator that leaks light still rings. Its natural frequencies are complex numbers. The real part sets the colour, and the imaginary part sets how fast the ringing dies away. These quasinormal modes control how a nanoresonator absorbs, scatters and emits light.

Finding them is hard because the problem is open. Light leaves the resonator and never returns, so the usual real-valued eigenvalue solvers do not apply. Standard methods use absorbing layers or outgoing-wave conditions, which make the eigenproblem nonlinear in the frequency.

In practice the modes of a 3D resonator are dense, and some cross or overlap. A sweep over wavelength that reads off peaks can miss weakly coupled modes. Tracking each mode as the geometry changes is also difficult.

The task is a solver that finds the lowest quasinormal modes of 3D nanoresonators reliably, identifies each one, and matches a converged reference on the hidden shapes.

## Why it matters

Nanophotonics and sensing groups would use a QNM solver on day one to rank resonators by how long they hold light, and to decide which mode to excite. The answer guides the geometry before any fabrication.

## The benchmark

Status: **needed**.

The sphere check uses exact Mie theory, and the held-out shapes below are kept back from the author. Silicon nanodisks and other shapes are compared with a converged FEM reference that the benchmark keeper computes for 15 shapes not given to the author, using a fine mesh with perfectly matched layers. The harness matches modes by order and field pattern, then compares complex frequencies and runtime on the stated node.

## What exists today

QNM methods are well established in theory, and boundary-element and FEM codes can find them for simple shapes. Open tools that find many 3D modes of general shapes reliably are less common. Mode tracking when modes cross, or when the material is strongly dispersive, is difficult, and results can depend on the boundary treatment. Users often sweep and read peaks, which can miss weak modes.

## Where to start

Begin with a sphere. Compute its lowest QNMs with a nonlinear eigensolver and a dispersive dielectric, and check against Mie theory. Add a perfectly matched layer boundary and check the imaginary parts. Then move to a silicon disk. Use a mode-tracking step along a sweep in size to follow each mode's identity. Report the identity of each mode in every case.

## What counts

Meets the target if all three lines pass on the hidden shapes. Partial credit for a correct sphere solver and a converged disk result, or for finding the lowest modes reliably even when the 3D runtime is over budget.
