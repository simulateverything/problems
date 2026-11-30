---
id: analytic-gradients-multireference-perturbation
title: Analytic gradients for multireference perturbation theory
short: A way to find the shape of a molecule on a multireference energy surface quickly, when several electronic states matter at once.
field: chemistry
tags:
- multireference
- perturbation theory
- gradients
- geometry optimization
- caspt2
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Geometry optimizations of strongly correlated molecules, such as bond-breaking and transition metal complexes, could run without finite-difference cost.
target:
- metric: Maximum error in analytic gradient components versus finite-difference gradients, on held-out molecules with 2 to 4 strongly correlated orbitals
  goal: ≤ 10⁻⁴ hartree per bohr
- metric: Optimized bond length error versus a reference optimization on the same surface, held-out molecules
  goal: ≤ 0.005 Å
- metric: Wall time for one gradient of a 40-atom molecule, one 32-core CPU node
  goal: ≤ 6 h
compute: A few CPU-months to derive, implement and test the gradient, and then many test runs. Each gradient for a mid-sized molecule takes hours on a multi-core node.
starting_points:
- name: OpenMolcas
  url: https://gitlab.com/Molcas/OpenMolcas
  note: Open multireference code that already has CASSCF and perturbation theory to extend.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with CASSCF tools that can serve as a testbed for gradient checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many molecules that break bonds or contain transition metals have several electronic states close in energy. Describing them needs a multireference method, which mixes several electron configurations, and a perturbation correction that adds the rest of the correlation energy. Finding the best geometry needs the gradient of the energy with respect to atom positions.

The problem is to derive and implement the analytic gradient for a standard multireference perturbation method, so that geometry optimizations can run without costly finite-difference steps. The gradient must agree with the numerical values to a tight tolerance, including on molecules whose active orbitals change as atoms move.

Fast gradients would turn multireference geometry searches from a rare, expensive task into a routine step.

## Why it matters

Inorganic and organometallic chemists need optimized structures for metal complexes where several spin states compete. On day one, a team could find the geometry of a manganese catalyst intermediate and check which spin state is lowest, without spending weeks on finite differences.

## The benchmark

Status: **needed**.

Reference gradients come from finite differences on a set of small molecules with known multireference character, generated before the method is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness compares analytic and numerical gradient components, then optimizes a set of geometries and compares bond lengths. Timings are measured on one 32-core CPU node.

## What exists today

Analytic gradients are available for some multireference methods, mainly for complete active space self-consistent field, and they are routine for single-reference methods. Perturbative multireference gradients are harder to implement and exist only in a few codes, often with limits on active space size or symmetry. Finite differences remain common and can be very slow.

## Where to start

Begin with the complete active space self-consistent field gradient in an open code and reproduce its finite-difference check. Add the perturbation correction term by term and test each one on small molecules. Use a simple diatomic first, then a molecule with two active orbitals. Track which terms dominate the error, since orbital rotation terms are the usual source of trouble.

## What counts

A submission meets the target if the analytic gradients agree with finite differences to 10⁻⁴ hartree per bohr on the held-out molecules and optimized bond lengths are within 0.005 Å. Partial credit goes to a verified gradient for CASSCF alone and to a correct perturbative term on diatomic test molecules.
