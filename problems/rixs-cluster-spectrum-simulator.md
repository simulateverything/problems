---
id: rixs-cluster-spectrum-simulator
title: A cluster simulator for resonant inelastic X-ray scattering
short: A simulator that predicts resonant inelastic X-ray scattering spectra, which show the low-energy excitations of correlated oxides.
field: quantum-matter
tags:
- rixs
- resonant x-ray scattering
- cluster model
- excitations
- correlated oxides
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Low-energy excitations in correlated oxides, such as magnons and orbital excitations, could be assigned from simulated spectra.
target:
- metric: RIXS intensity vs exact diagonalization of a 4-site cluster with a core hole, relative error over energy loss
  goal: ≤ 3 %
- metric: Position of the lowest excitation vs the reference cluster result, absolute error
  goal: ≤ 5 meV
- metric: Wall time for a momentum scan of 50 points on a 12-site cluster, one 64-core CPU node
  goal: ≤ 3 h
compute: Exact diagonalization of intermediate-state Hamiltonians containing a core hole, for each incident energy and momentum. A CPU node is enough for small clusters.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for diagonalising small quantum systems, useful for cluster checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Resonant inelastic X-ray scattering, or RIXS, shines X-rays at a resonance of a metal ion and measures the energy lost by the scattered photon. The loss reveals low-energy excitations, such as magnetic and orbital ones, which are often hard to see by other means. The spectrum depends on the core hole, the local electron structure and the momentum transfer.

Simulating RIXS needs the intermediate states with the core hole, and the dipole transitions in and out, which means exact diagonalization on clusters. Cluster sizes limit what can be included, and the result depends on how the cluster is embedded.

The task is a simulator that computes RIXS spectra from a correlated cluster model, at several momenta and energies, and that agrees with exact references on small clusters.

## Why it matters

Experimentalists who study correlated oxides use RIXS to measure excitations across the Brillouin zone. A simulator gives them a model spectrum to compare with, and tells them which excitations a model predicts.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a four-site cluster with a core hole, where the full intermediate-state calculation is exact. The benchmark uses parameters fixed after the simulator is frozen, and a 12-site cluster with a converged reference held back for the final check. The harness reports the intensity error over energy loss, the lowest excitation error, and the momentum scan time on one reference node.

## What exists today

Cluster-based RIXS simulators exist and are used for many oxides, with exact diagonalization for small clusters. Their core-hole treatment and cluster embedding differ, and results for the same material can vary. Benchmarked comparisons across codes are scarce.

## Where to start

- Compute the RIXS spectrum of a single-site cluster with a core hole, and check against the exact result.
- Extend to four sites, and test the lowest excitation energy.
- Add the momentum dependence, and compare with the reference.
- Scan to 12 sites with the held-out parameters.

## What counts

Meeting the intensity and excitation targets on the held-out parameters earns full credit. A simulator that matches the four-site cluster earns partial credit.
