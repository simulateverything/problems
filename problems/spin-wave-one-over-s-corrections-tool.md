---
id: spin-wave-one-over-s-corrections-tool
title: A spin-wave calculator with 1/S corrections for noncollinear magnets
short: A tool that predicts magnon spectra of ordered magnets with corrections beyond classical spin-wave theory, checked against exact small-cluster results.
field: quantum-matter
tags:
- spin-waves
- magnons
- noncollinear-magnets
- 1/s-expansion
- neutron-scattering
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could quickly check the magnon spectrum of a proposed model for an ordered magnet, with a quantum correction they can trust.
target:
- metric: Magnon energies at the high-symmetry points for a noncollinear triangular antiferromagnet with spin S = 1/2, against exact diagonalization or a converged reference, relative error
  goal: ≤ 10%
- metric: Sublattice magnetisation with the 1/S correction, against a converged quantum Monte Carlo reference, absolute error
  goal: ≤ 0.02
- metric: Wall time for one spectrum on a 64×64 momentum grid, one 8-core CPU node
  goal: ≤ 5 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes on a laptop CPU for each model point.
starting_points:
- name: SpinW
  url: https://spinw.org
  note: An open package for spin-wave calculations of magnetic structures, which can serve as a classical baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Magnetic materials that order at low temperature have excitations called magnons, which neutron scattering measures. Classical spin-wave theory gives the spectrum quickly, and it works well for large spins that are close to classical. For small spins, the quantum fluctuations shift the spectrum and the magnetisation, and classical theory is not enough.

The first correction is the expansion in one over the spin size, which can be added systematically. It is cheap but it is only accurate when the expansion converges, and the size of the correction is not always clear beforehand.

The task is to build a spin-wave calculator for noncollinear magnets that includes the first correction in one over the spin size. It must give magnon energies and magnetisation for a spin-one-half triangular antiferromagnet close to trusted results.

## Why it matters

Neutron scattering groups analysing data on magnets with a known or proposed order would use it on day one to see whether spin-wave theory with a quantum correction is good enough to explain the measured magnon energies.

## The benchmark

Status: **needed**.

Exact diagonalization on small clusters and converged quantum Monte Carlo results for the sublattice magnetisation are the references. The benchmark keepers choose held-out exchange parameters and spin sizes after the tool is frozen. Reference hardware is one 8-core CPU node. The harness reports the magnon error, the magnetisation error and the run time.

## What exists today

Linear spin-wave theory is standard and implemented in several open packages. The first correction in one over the spin size is known for many models and is implemented in some research codes. Its accuracy for spin one-half noncollinear magnets is limited and is best checked case by case.

## Where to start

Compute the classical spin-wave spectrum of the triangular antiferromagnet and check it against a known result. Add the first correction in one over the spin size, and compare the magnon energies with exact diagonalization on small clusters. Then compute the sublattice magnetisation and compare with the quantum Monte Carlo reference on the held-out parameters.

## What counts

Meets the target if the magnon, magnetisation and time lines hold on held-out parameters. Partial credit goes to a classical spectrum that matches a known limit and to a corrected magnetisation within 0.05 of the reference.
