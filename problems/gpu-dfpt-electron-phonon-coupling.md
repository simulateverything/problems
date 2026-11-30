---
id: gpu-dfpt-electron-phonon-coupling
title: A GPU density functional perturbation code for electron-phonon coupling
short: A GPU port of the phonon and electron-phonon step of a density functional code, so that superconductivity inputs come out faster.
field: quantum-matter
tags:
- dfpt
- electron-phonon
- gpu
- phonons
- superconductivity
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Screening of conventional superconductors and hydrides could run at several times the current rate on the same hardware, which makes large surveys practical.
target:
- metric: Electron-phonon coupling constant λ and logarithmic average phonon frequency for 10 test materials, against the reference code, relative error
  goal: ≤ 0.5%
- metric: Phonon frequencies on a 6×6×6 grid, against the reference code, maximum absolute error
  goal: ≤ 0.1 cm⁻¹
- metric: Wall time for the full phonon and electron-phonon step on one 12-atom cell, one H100 GPU against one 32-core CPU node
  goal: ≥ 5× faster
- metric: Licence
  goal: OSI-approved, builds from source
compute: Hours per compound on one GPU. The reference runs on the same cell take a similar time on a CPU node.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional code with phonon and electron-phonon routines that a GPU version can be checked against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The electron-phonon coupling sets how strongly electrons pair through lattice vibrations. It is calculated from the way the electronic states respond to atomic displacements, which is the job of density functional perturbation theory. For each displacement pattern, the response must be solved for every momentum, and the cost is large.

Graphics processors can do the large matrix operations much faster, but the perturbation solver has irregular steps that do not map cleanly onto them. The port must keep every result the same as the reference within small tolerances.

The task is to port the phonon and electron-phonon part of a density functional perturbation code to a GPU. It must give the same coupling constants and phonon frequencies as the reference on test materials, and be substantially faster on one 12-atom cell.

## Why it matters

Groups running large superconductivity surveys would use it on day one to get the same coupling inputs faster, so that more compounds can be checked in a given budget.

## The benchmark

Status: **needed**.

The reference is the CPU run of the existing code on the same test materials with the same settings. The benchmark keepers choose 10 held-out materials after the port is frozen, and both codes are run on the same inputs. Reference hardware is one 32-core CPU node for the reference and one H100 GPU for the port. The harness reports the coupling and frequency errors and the speed-up.

## What exists today

Density functional perturbation codes run on CPUs and are standard in the field. Some GPU support exists for parts of the workflow, and it is not uniform across the phonon and electron-phonon steps. Speed-ups are reported as the total for a full workflow, which hides the cost of the phonon step.

## Where to start

Port the phonon response solver for one k-point and check the frequencies against the reference code. Add the electron-phonon matrix elements and compare the coupling on a simple metal. Extend to a 12-atom cell and measure the speed-up. Then run the held-out materials and report the largest errors.

## What counts

Meets the target if the coupling, frequency and speed-up lines hold on the held-out materials. Partial credit goes to matching phonon frequencies on one simple metal and to a GPU speed-up of 2× for the phonon step on a 12-atom cell.
