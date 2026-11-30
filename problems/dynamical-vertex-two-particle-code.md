---
id: dynamical-vertex-two-particle-code
title: A dynamical vertex approximation code for two-particle vertices
short: A code that goes beyond DMFT by including two-particle correlations, so that collective effects in correlated metals can be captured.
field: quantum-matter
tags:
- dynamical-vertex-approximation
- two-particle
- vertex
- correlated-metals
- beyond-dmft
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could estimate how strongly electrons fluctuate together in correlated metals, which controls many ordering tendencies that DMFT misses.
target:
- metric: Local two-particle vertex, against a converged exact-diagonalization or quantum Monte Carlo reference on a 2D Hubbard cluster, relative error
  goal: ≤ 10%
- metric: Estimated ordering temperature for a held-out model, against a trusted quantum Monte Carlo result, error
  goal: ≤ 0.02 t
- metric: Wall time for one self-consistent vertex calculation at intermediate coupling, one 128-core CPU node
  goal: ≤ 72 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Thousands of CPU-hours per parameter point. Frequency grids drive most of the cost.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: Open many-body toolkit that DMFT-based vertex codes can build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dynamical mean-field theory captures local electron behaviour well, but it ignores correlations between electrons at different places. Those correlations matter for magnetism, charge ordering and pairing tendencies. Dynamical vertex approximation adds them back by building on the DMFT solution with two-particle vertices.

The method needs the two-particle vertex on many frequency points, and the equations are coupled. Errors in one part spread to the rest. Results can change with the frequency cutoff, and it is hard to tell whether a shift is physical or a numerical artifact.

The task is to write a vertex code that starts from a DMFT solution, computes the two-particle vertex and feeds it back into a self-consistent loop. It must give an ordering temperature for held-out models, checked against trusted results.

## Why it matters

Theorists modelling correlated metals near magnetic or charge-ordering transitions would use it on day one to see whether beyond-DMFT correlations move the transition, where DMFT alone cannot.

## The benchmark

Status: **needed**.

Converged exact-diagonalization or quantum Monte Carlo results on small two-dimensional Hubbard clusters are the references for the vertex test. Held-out models with ordering temperatures are chosen by the benchmark keepers after the code is frozen, and reference values come from a trusted quantum Monte Carlo code. Reference hardware is one 128-core CPU node. The harness reports vertex errors, ordering temperature errors and run times.

## What exists today

Dynamical vertex methods have been applied to several Hubbard-type models in research codes. They are costly and sensitive to frequency cutoffs, and results for the same model often differ between groups. No open code with a documented convergence study on held-out models is widely used.

## Where to start

Reproduce a published vertex result for a single-orbital two-dimensional Hubbard model at weak coupling. Check the frequency convergence and the local vertex against exact diagonalization on a small cluster. Then add the self-consistent feedback to DMFT, and scan the coupling to find the ordering temperature. Compare against the quantum Monte Carlo reference on the held-out parameters.

## What counts

Meets the target if the vertex, ordering temperature and time lines hold on held-out models. Partial credit goes to a code that reproduces a published weak-coupling vertex and to one that reports a converged ordering temperature within 0.05 t.
