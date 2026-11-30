---
id: cluster-dmft-two-orbital-code
title: A cluster DMFT code for momentum-dependent self-energies
short: A cluster extension of DMFT that captures how a correlated electron's energy depends on its momentum, for two-orbital metals.
field: quantum-matter
tags:
- cluster-dmft
- momentum-dependence
- self-energy
- two-orbital
- correlated-metals
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could predict momentum-resolved band structure in correlated metals, which is what angle-resolved photoemission measures, instead of a single average.
target:
- metric: Momentum-resolved self-energy on a 4-site cluster, against exact diagonalization of a small test cluster, maximum error
  goal: ≤ 5%
- metric: Band-structure ordering of two bands at the Fermi level, against a converged 8-site cluster result, fraction of points that agree
  goal: ≥ 95%
- metric: Wall time for one self-consistent 4-site, 2-orbital calculation, one 64-core CPU node
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Tens of CPU-hours per parameter point on one node. Larger clusters need many more hours.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: Has tools for lattice and cluster many-body calculations built on DMFT loops.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard DMFT treats each atom on its own. It gets the average behaviour of a correlated metal right, but it misses how the electron energy depends on direction in the crystal. Cluster extensions fix this by solving a small group of sites together. The larger the cluster, the more of this momentum dependence is captured.

The cost grows quickly with cluster size, and the results depend on the way the cluster is mapped back onto the lattice. Different mapping schemes give different answers for the same model. Many codes also struggle when there are two or more orbitals per site.

The task is to build a cluster DMFT code for a two-orbital model. It should give a momentum-resolved self-energy, converge in cluster size, and show which bands cross the Fermi level in the right order.

## Why it matters

Theorists modelling correlated metals would use it on day one to compare their model with angle-resolved photoemission data, which shows how electron energy depends on momentum.

## The benchmark

Status: **needed**.

Test clusters with two sites are solved by exact diagonalization, so their answers are exact. Larger clusters are checked against a converged 8-site result from a trusted reference code, on parameter sets that the benchmark keepers choose after the code is frozen. Reference hardware is one 64-core CPU node. The harness reports the self-energy error, the band ordering and the run time.

## What exists today

Cluster DMFT methods are established, and several research codes use them for single-orbital models. Two-orbital and multi-orbital cases exist but are slower and less tested. Results usually depend on the choice of cluster mapping, and open codes with a documented, convergent workflow are rare.

## Where to start

Begin with a single-orbital two-site cluster and check the self-energy against exact diagonalization. Add the cluster mapping that preserves lattice symmetry, and test whether the result depends on the mapping. Move to two orbitals per site, then to four-site clusters. Track convergence in cluster size at each step, and report the band ordering as a separate check.

## What counts

Meets the target if all four lines hold on held-out parameter sets. Partial credit goes to exact agreement for two-site single-orbital clusters and to a two-orbital two-site code that matches exact diagonalization.
