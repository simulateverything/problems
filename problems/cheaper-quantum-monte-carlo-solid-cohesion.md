---
id: cheaper-quantum-monte-carlo-solid-cohesion
title: Cheaper quantum Monte Carlo for cohesive energies of solids
short: A faster version of a high-accuracy quantum simulation method, which gives the binding energy of a solid with reference-level accuracy at lower cost.
field: materials
tags:
- quantum-monte-carlo
- cohesive-energy
- solids
- high-accuracy
- electronic-structure
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Benchmark makers could produce reference binding energies for many solids, which would let other, cheaper methods be checked against them.
target:
- metric: Cohesive energies of 20 held-out simple solids against experimental values, with the reference method's uncertainty
  goal: Error ≤ 0.05 eV per atom
- metric: Cost of one cohesive energy for a 16-atom cell, one H100 GPU
  goal: ≤ 24 hours
- metric: Agreement with an established quantum Monte Carlo reference on the same cells
  goal: Difference ≤ 0.02 eV per atom
compute: Several GPUs for each cohesive energy, for many days in total. The cost comes from the statistical sampling needed for small error bars.
starting_points:
- name: QMCPACK
  url: https://github.com/QMCPACK/qmcpack
  note: An open quantum Monte Carlo code for solids and molecules, to use as the reference method and the base for changes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Quantum Monte Carlo is among the most accurate methods for the electrons in a solid. It gives cohesive energies, the binding energy per atom, with small errors when it is done well. Its cost is very high, because the statistical error falls slowly with more samples, and the wavefunctions must be good. Many solids have been done only once or on small cells.

This cost limits how many solids can be checked, and it limits the reference data available to test cheaper methods. A faster sampling scheme or a better trial wavefunction could cut the cost while keeping the accuracy.

The ask is a faster quantum Monte Carlo workflow for solid cohesive energies, which reaches reference accuracy on held-out simple solids and costs at most a day on one GPU for a 16-atom cell.

## Why it matters

Benchmark groups and developers of cheaper electronic structure methods would use it on day one. They would generate reference cohesive energies for a list of solids, and test their cheaper methods against those numbers.

## The benchmark

Status: **needed**.

Reference data are measured cohesive energies from published thermochemical compilations for simple solids, and quantum Monte Carlo results on the same cells from an established reference workflow. The benchmark keepers hold back a held-out set of 20 simple solids that are not released. The harness reports the error against experiment, the agreement with the reference workflow, and the cost on one H100 GPU.

## What exists today

QMCPACK and other open quantum Monte Carlo codes give accurate cohesive energies for simple solids, but each result takes many GPU-days and is often run once. Coupled-cluster methods are accurate for small cells, but they scale poorly with size. Few open workflows are tested on a large held-out set with a cost target.

## Where to start

Reproduce a published cohesive energy for one simple solid with the open code, and record the cost of each stage. Test a better trial wavefunction on a small cell to lower the variance. Use a sampling scheme that reduces the number of steps for the same error bar. Check the result against the reference workflow before extending to the held-out set.

## What counts

Meeting the target needs the experimental error, the cost and the agreement with the reference workflow together. Partial results are a reproduced published result at lower cost on one solid, and a measured variance reduction on the reference cell.
