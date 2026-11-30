---
id: gpu-hybrid-functional-grid-integration-validated
title: GPU numerical integration for hybrid density functionals
short: A graphics-card version of the grid step that evaluates density functional energies, checked against trusted codes at a stated tolerance.
field: chemistry
tags:
- gpu
- density functional theory
- numerical integration
- quadrature
- hybrid functionals
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Hybrid density functional calculations on drug-sized molecules could run at the same speed as Hartree-Fock on a single graphics card.
target:
- metric: Maximum deviation in total energy versus a trusted CPU reference code, same functional, grid and basis, held-out molecules
  goal: ≤ 10⁻⁶ hartree
- metric: Wall time for a B3LYP single point on a 150-atom molecule, one H100 GPU
  goal: ≤ 5 min
- metric: Speedup of the exchange-correlation step over the same step on one 32-core CPU node with the reference code
  goal: ≥ 20 times faster
compute: A few CPU-weeks to implement and validate the grid kernels. Validation runs on a few dozen molecules take a day on one GPU.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with the CPU grid integration that serves as the reference for each number.
- name: Libxc
  url: https://gitlab.com/libxc/libxc
  note: Library of functional forms whose evaluation can be ported and checked one by one.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Density functional calculations evaluate the energy by summing contributions on a grid of points around the atoms. For hybrid functionals this grid step sits next to the exact exchange step, and together they set the run time for medium molecules. Porting the grid step to a graphics card is simple in principle, but the tolerance has to be kept tight.

The problem is to write a GPU version of the grid integration and the functional evaluation that matches a trusted CPU code to a stated tolerance across a range of hybrid functionals. The port must handle the grid pruning and the numerical stability tricks used in the reference code, and it must run on one GPU for molecules of around 150 atoms.

With this in place, hybrid functional calculations would be as quick to run as Hartree-Fock on the same card.

## Why it matters

Drug discovery and materials groups use hybrid density functionals for most of their energies. On day one, a team could run a B3LYP single point on each conformer of a 150-atom candidate and rank them the same afternoon.

## The benchmark

Status: **needed**.

Reference energies come from the CPU grid integration in a trusted code, for the same functional, grid and basis, produced before the port is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness compares total energies and gradients where they are available, then times one B3LYP single point on a 150-atom molecule on one H100 GPU and on one 32-core CPU node.

## What exists today

GPU grid integration is available in some open codes and works well for common functionals. Accuracy is usually at the level of micro-hartrees, but unusual functionals, very fine grids and large molecules expose differences between implementations. Multi-GPU support is less common.

## Where to start

Begin with a single functional, such as the local density approximation, and match the CPU energy on a small molecule. Add the gradient-dependent functionals and check each against the reference. Then add the hybrid exchange step and time the full calculation. Keep a table of differences by grid size so that any tolerance violation can be traced.

## What counts

A submission meets the target if held-out energies agree to 10⁻⁶ hartree and a B3LYP single point on a 150-atom molecule runs within 5 minutes on one H100. Partial credit goes to a validated port of one common functional and to a documented tolerance table across grid sizes.
