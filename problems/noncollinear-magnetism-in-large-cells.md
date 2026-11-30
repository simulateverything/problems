---
id: noncollinear-magnetism-in-large-cells
title: Efficient non-collinear magnetism solver for large bulk cells
short: A faster electron calculation for magnetic crystals whose magnetic moments point in different directions, which is often needed to get the right ground state.
field: materials
tags:
- magnetism
- non-collinear
- density-functional-theory
- spin
- solids
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Materials researchers could predict the magnetic order of frustrated or spin-canted bulk solids in one run, instead of guessing the pattern and checking each case by hand.
target:
- metric: Magnetic moments on each atom against measured neutron diffraction moments for held-out magnetic solids
  goal: Error ≤ 0.2 μB
- metric: Ground-state magnetic order (collinear or not, and its pattern) against measured order for held-out compounds
  goal: Correct in ≥ 85 % of cases
- metric: Wall time for a 200-atom magnetic cell, one H100 GPU
  goal: ≤ 24 hours
compute: A GPU for each cell. Non-collinear calculations need about twice the work of collinear ones, and large cells multiply the cost.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Has non-collinear spin support in its plane-wave code and is a reference for the magnetic settings.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many magnetic crystals have spins that point in different directions, forming spirals, canted or frustrated patterns. Standard calculations assume that spins are parallel or antiparallel, so they can miss the true ground state or give the wrong moments. Non-collinear calculations allow any direction, but they need about twice the work, and the search over patterns multiplies the cost.

Many published magnetic results are either checked on small cells or use the simplest pattern because the full search was too costly. Large cells, which are needed for spirals and for doped systems, are the main gap.

The ask is a non-collinear solver that handles large magnetic cells on one GPU, finds the ground-state order without expert input, and gives moments that match measured neutron data on compounds held back from testing.

## Why it matters

Researchers in spintronics and quantum materials would use it on day one. They would set a crystal structure, let the solver find the magnetic order and its moments, and decide which compounds to study in the lab.

## The benchmark

Status: **needed**.

Reference data are measured magnetic moments and ordering patterns from published neutron diffraction studies of magnetic compounds. The benchmark keepers hold back a held-out set of compounds that is not released. The harness reports the moment error, the ordering accuracy on the held-out set, and the wall time for a 200-atom cell on one H100 GPU.

## What exists today

Plane-wave codes such as Quantum ESPRESSO and ABINIT support non-collinear spin, and expert users run them for small cells. Searching over magnetic patterns is usually done by hand. Large non-collinear calculations are rare, and few open tools are tested on many held-out compounds against neutron data.

## Where to start

Begin with a small non-collinear case with a known spiral pattern, and check that the solver finds it from random starting directions. Add a search over candidate cells, and test the moments on a published compound. Time the calculation on a 200-atom cell and find the cost centre. Then run a held-out set of compounds, and compare the ordering with the neutron data.

## What counts

Meeting the target needs the moment error, the ordering accuracy and the wall time together. Partial results are a solver that finds a known spiral from random starts, and an ordering that matches neutron data for one class of compounds.
