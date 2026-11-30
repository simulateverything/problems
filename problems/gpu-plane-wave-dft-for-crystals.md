---
id: gpu-plane-wave-dft-for-crystals
title: GPU port of a plane-wave electronic structure code for crystals
short: A graphics-card version of a standard quantum calculation of the electrons in a crystal, so that a bulk solid can be solved in minutes instead of hours.
field: materials
tags:
- density-functional-theory
- gpu
- plane-waves
- crystals
- electronic-structure
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Materials researchers could screen the electronic properties of many bulk crystals in a day on one GPU node, rather than queuing jobs on a cluster.
target:
- metric: Total energy and band energies for 20 bulk crystals, against the same calculation from a trusted CPU code with the same settings
  goal: Difference ≤ 1 meV per atom
- metric: Wall time for a 100-atom cell with converged k-points, one H100 GPU, against the CPU code on one 64-core node
  goal: ≥ 5 times faster
- metric: Forces and stress for held-out structures, against the CPU code on the same inputs
  goal: Difference ≤ 1 meV/Å and ≤ 0.1 GPa
compute: One GPU for each calculation. A new GPU port needs careful testing, but each test case is small and the reference runs are cheap.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: An open plane-wave code with a reference CPU implementation to check the port against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Density functional theory is the workhorse for computing the electrons in a crystal. It gives the energy, the band structure and the forces, and it underpins most of the screening done for batteries and semiconductors. Plane-wave codes are the usual route for bulk solids, and they are accurate when set up correctly.

The cost is the problem. A realistic cell with a fine set of sampling points can take hours on a CPU cluster, and screening thousands of crystals needs far more time than most groups have. Graphics cards are fast for the linear algebra at the heart of these codes, but the port must keep the results the same.

The ask is a GPU port of a standard plane-wave code, which reproduces the energies, forces and stresses of the CPU code to tight tolerances, and which runs a 100-atom cell on one GPU much faster than the CPU code on one node.

## Why it matters

Materials screening groups and battery and semiconductor researchers would use it on day one. They would run their list of crystals, get the energies and band structures, and rank the candidates for the next step.

## The benchmark

Status: **needed**.

Reference data are the energies, forces and stresses from a trusted CPU plane-wave code, run with the same pseudopotentials and cutoffs on the same crystals. The benchmark keepers hold back a held-out set of 20 crystals and their structures, which is not released. The harness compares the GPU and CPU results on the held-out set and times one 100-atom cell on one H100 GPU and one 64-core CPU node.

## What exists today

Quantum ESPRESSO, ABINIT and VASP are established plane-wave codes, and several have GPU backends that run many common calculations faster than their CPU versions. Their GPU support differs by feature, and some calculations, such as hybrid functionals or large k-point sets, still run mainly on CPUs. A GPU port that matches the reference on all standard features is not yet common in open codes.

## Where to start

Pick one open plane-wave code and one standard feature set, such as a PBE calculation for bulk metals and semiconductors. Port the largest cost, usually the Hamiltonian application and the eigensolver, to the GPU. Compare energies and forces on a small set of crystals, and then time a 100-atom cell. Extend to the rest of the feature set only after the first set matches to the tolerance.

## What counts

Meeting the target needs the accuracy agreement, the forces test and the speed-up together. Partial results are a GPU run that matches the CPU energies on the standard feature set, and a speed-up on one feature at a matching accuracy.
