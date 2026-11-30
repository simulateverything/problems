---
id: gpu-semiempirical-screening-tolerance-checked
title: GPU semi-empirical quantum chemistry for screening
short: A graphics-card version of a fast approximate quantum method, checked against its own reference implementation so that screening results are trustworthy.
field: chemistry
tags:
- gpu
- semi-empirical
- screening
- tight binding
- quantum chemistry
difficulty: 16
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could screen tens of thousands of molecular structures in a day on one graphics card, with a known tolerance against the reference method.
target:
- metric: Maximum deviation in total energy and gradient versus the CPU reference implementation of the same method, held-out molecules
  goal: ≤ 10⁻⁶ hartree and ≤ 10⁻⁵ hartree per bohr
- metric: Throughput for 1000 structures of 50 atoms each, one H100 GPU
  goal: ≤ 30 min
- metric: Speedup over the CPU reference on one 32-core CPU node
  goal: ≥ 20 times faster
compute: A few CPU-weeks to port and test the kernels. Validation on a few thousand structures takes a few hours on one GPU.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical tight-binding code whose CPU results are the reference for the port.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for atomic structures that can drive large screening runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Semi-empirical quantum methods simplify the electron problem using fitted parameters, which makes them fast enough to screen thousands of molecular structures. They are still too slow for very large libraries when run on a CPU, because each structure needs many small matrix steps that do not fill the processor.

The problem is to port one such method to a graphics card so that a large batch of structures runs in parallel, with energies and gradients matching the CPU reference to a stated tolerance. The port must keep the results the same on held-out molecules and must not change the method's physics.

A fast and faithful port would turn large structure screening into a routine batch job.

## Why it matters

Conformer search and virtual screening teams need energies for many thousands of structures before they spend time on higher-level methods. On day one, a team could rank a library of ten thousand conformers overnight and send the best hundred to a more accurate calculation.

## The benchmark

Status: **needed**.

Reference energies and gradients come from the CPU implementation of the same method, on held-out molecules chosen once by the benchmark keepers and never used in development. The harness compares every energy and gradient component with the reference, and times a batch of 1000 structures of 50 atoms on one H100 GPU and on one 32-core CPU node.

## What exists today

The CPU reference runs fast enough for a few thousand structures per hour on a node, and GPU ports of some semi-empirical methods exist in research codes. Batch throughput is usually limited by memory transfers rather than arithmetic. Accuracy relative to the CPU code is generally good but not always documented.

## Where to start

Begin with the energy of a single structure and match the CPU value to the tolerance. Add the gradient and check it against finite differences. Then batch many structures together and measure where the time goes. Reduce memory transfers by keeping the matrices on the card between steps.

## What counts

A submission meets the target if energies and gradients agree with the reference to the stated tolerance on held-out molecules and 1000 structures of 50 atoms run within 30 minutes on one H100. Partial credit goes to a validated energy port and to a batched gradient that matches the reference.
