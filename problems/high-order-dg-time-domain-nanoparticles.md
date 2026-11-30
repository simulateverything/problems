---
id: high-order-dg-time-domain-nanoparticles
title: High-order DG solver for curved plasmonic nanoparticles
short: An accurate time-domain solver for light scattering off metal nanoparticles with curved shapes, using high-order elements.
field: photonics
tags:
- discontinuous-galerkin
- plasmonics
- time-domain
- nanoparticles
- curved-geometry
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Plasmonics researchers could model real, rounded nanoparticles without stair-step errors, so sensor and catalyst designs match what is built.
target:
- metric: Scattering cross-section of a gold sphere vs Mie theory, worst relative error over 20 wavelengths
  goal: ≤ 0.1 %
- metric: Observed order of convergence on a curved dimer, against a finer solution of the same code
  goal: ≥ 4
- metric: Wall time for a 50 nm dimer at 1 % field accuracy, one 32-core CPU node
  goal: ≤ 30 min
compute: A 32-core CPU node for development and refinement studies, with an open mesh generator. Several GPU-days may be needed for the full benchmark set.
starting_points:
- name: MFEM
  url: https://github.com/mfem/mfem
  note: Finite element library with high-order and discontinuous spaces, a good base for a DG code.
- name: Gmsh
  url: https://gmsh.info
  note: Open mesh generator that can produce curved, high-order meshes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Light makes the electrons in a metal nanoparticle slosh back and forth. These collective waves are called plasmons. They are used in sensors, colour filters and catalysts. The shape of a particle sets its resonance, so the details of the surface matter.

Real particles have rounded corners and curved faces. Many simulation codes approximate them with small blocks or flat triangles. That approximation can create errors larger than the effect a designer wants to see.

Discontinuous Galerkin, or DG, methods solve Maxwell's equations on meshes of small elements that can be curved. They use high-order polynomials inside each element, so they reach high accuracy with fewer unknowns. Making DG work well with curved elements in the time domain, with stable time stepping and a dispersive metal model, is not simple.

The task is a time-domain DG solver for metal nanoparticles with curved boundaries. It must show a measured order of accuracy on curved shapes, and match exact theory on the sphere.

## Why it matters

Plasmonics and nanophotonics groups would use this to design sensors and colour surfaces. On day one they could compare curved and flat-faced models of a real particle and see whether the surface details change the answer they need.

## The benchmark

Status: **needed**.

The sphere case uses Mie theory, an exact solution, so its error is known without a reference code. The dimer and other curved shapes are checked against a finer mesh of the same solver and against a boundary-element reference. The benchmark keeper generates these on held-out shapes the author never sees, after the code is frozen. Speed is timed on a 32-core CPU node. The harness reports the observed convergence order from three refinement levels.

## What exists today

General finite element and DG libraries can handle curved meshes, and MFEM is a strong open base. Few open solvers combine a DG Maxwell code, curved elements, a dispersive metal model and stable time stepping in one package. Most plasmonics work relies on boundary-element codes, which suit simple shapes, or on FDTD with staircase or subpixel corrections. Those routes work for many cases but lose accuracy near tight gaps and sharp curved features.

## Where to start

Start with the sphere. Solve it with a DG method on a curved spherical mesh and compare against Mie theory across a wavelength range. Add a Drude-Lorentz gold model next. Then build the dimer mesh in Gmsh with curved faces and run a refinement study. Use an explicit time stepper with a stability check before tuning it. Keep the flux and material code in one place so the same kernel handles curved and flat elements. A working sphere case is already a credible partial result.

## What counts

Meets the target when the sphere error and convergence lines pass on unseen shapes and the timing line passes. Partial credit for a correct sphere solver, or for demonstrated convergence on curved geometry even when runtime is over budget.
