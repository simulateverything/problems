---
id: gpu-capacitance-extraction-chip-layouts
title: GPU capacitance extraction for multi-qubit chip layouts
short: A fast solver that works out how strongly every metal piece on a superconducting chip couples to every other one.
field: quantum-tech
tags:
- superconducting
- electromagnetics
- capacitance
- finite element
- gpu
- chip design
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Designers could check coupling between dozens of qubits and resonators in one run, instead of splitting the chip into small pieces by hand.
target:
- metric: Capacitance matrix entries vs a converged finite-element reference, relative error on the largest entries, held-out layouts
  goal: ≤ 1%
- metric: Wall time for a 50-qubit chip layout, one H100 GPU
  goal: ≤ 1 h
- metric: Peak memory for a 50-qubit chip layout, one H100 GPU
  goal: ≤ 80 GB
compute: A single chip run should fit on one GPU node. Validation needs converged reference runs on a CPU cluster, which can take days for the largest test layouts.
starting_points:
- name: Palace
  url: https://github.com/awslabs/palace
  note: Open finite-element electromagnetic solver aimed at superconducting and quantum circuit problems.
- name: Elmer FEM
  url: https://www.elmerfem.org
  note: Long-standing open multiphysics finite-element package that can compute capacitance of 3D structures.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

On a superconducting chip, every piece of metal can store charge and couple to every other piece. Those couplings set how qubits talk to each other and how they talk to the outside world. To find them, engineers compute a capacitance matrix from the 3D shape of the metal and the surrounding materials. The matrix is large and has many small entries that still matter for crosstalk.

Finite-element solvers can compute this matrix with high accuracy, but the mesh needed for thin metal films and tiny gaps is very fine. For a chip with dozens of qubits and many resonators, the problem becomes large, and designers often cut the chip into smaller pieces that may miss long-range coupling.

The open problem is a GPU solver that handles a whole multi-qubit layout in one run. It needs an accurate mesh near thin films, a solver that uses the GPU well, and a way to keep all the small entries that matter.

## Why it matters

Chip designers use the capacitance matrix to set resonator frequencies, coupling strengths and the expected crosstalk. Groups that design and fabricate their own devices run this step for every new layout, so a faster and complete solver shortens each design loop.

## The benchmark

Status: **needed**.

Reference matrices come from converged runs of a well-known open finite-element solver on the same geometry, with the mesh refined until the result stops changing. The test set contains layouts from several families, including ones with long, thin resonators and ones with dense qubit arrays, and these layouts are generated after the solver code is frozen. The harness compares every matrix entry above a fixed threshold and records wall time and peak memory on one H100 GPU.

## What exists today

Open finite-element codes such as Palace and Elmer can compute capacitance and related quantities for 3D structures, and they give accurate answers. GPU support exists in some of these codes for parts of the work, but the full capacitance workflow for a large multi-qubit chip is usually run on many CPU cores and can take many hours. Commercial tools are widely used in industry but are not open. A realistic open gap remains in turning a full chip into one accurate matrix on one GPU in an hour.

## Where to start

Start from a mesh generator that refines automatically near thin metal films and small gaps. Use a multigrid or domain-decomposition preconditioner so the linear system fits the GPU. Check the matrix against a converged CPU reference on small layouts first, then scale up. Test how many of the small off-diagonal entries are needed to keep the crosstalk prediction correct, and drop the rest only if the error stays within the target.

## What counts

Meets the target when all three lines are met on the held-out layouts. Partial credit is given for a solver that meets the accuracy line on layouts up to 20 qubits, or that meets the time line but reaches the accuracy line only on the largest entries.
