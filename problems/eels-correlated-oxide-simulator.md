---
id: eels-correlated-oxide-simulator
title: An electron energy loss simulator for correlated oxides
short: A simulator that predicts electron energy loss spectra of correlated oxides, so that the excitations seen in an electron microscope can be read against a model.
field: quantum-matter
tags:
- electron energy loss
- eels
- correlated oxides
- excitations
- transmission microscopy
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Nanoscale excitation maps taken in an electron microscope could be interpreted with the same model that explains bulk spectra.
target:
- metric: Loss function vs exact diagonalization of a 6-site cluster with a fixed momentum transfer, relative error over energy loss
  goal: ≤ 3 %
- metric: Energy of the main plasmon-like peak vs a converged reference for a metal model, absolute error
  goal: ≤ 20 meV
- metric: Wall time for one spectrum with 500 energy points, one 64-core CPU node
  goal: ≤ 1 h
compute: Response functions on a momentum grid, with a many-body self-energy and a broadening step. A CPU node is enough for lattice models.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for diagonalising small quantum systems, useful for the cluster reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electron energy loss spectroscopy measures how much energy fast electrons lose when they pass through a thin sample. The loss spectrum shows collective modes, such as plasmons, and single-electron excitations. In correlated oxides, the spectrum can carry information about interactions that other probes miss.

Simulating it needs the loss function, which is a response function of the electrons, at the chosen momentum transfer. Many-body effects change its shape, and simple free-electron models can misplace the main peaks.

The task is a simulator that takes a correlated lattice model and a momentum transfer, and returns the electron energy loss spectrum. It should match exact cluster results and should agree with a converged reference for a metal model.

## Why it matters

Electron microscopists who study oxides use energy loss spectra to map excitations at the nanoscale. A simulator tells them what a model predicts for the same spectrum, so that they can test it against their own data.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a six-site cluster at a fixed momentum transfer, and from a converged reference for a metal model. The benchmark uses parameters fixed after the simulator is frozen, and a second set held back for the final check. The harness reports the loss function error on the cluster, the plasmon energy error, and the run time for one spectrum on one reference node.

## What exists today

Energy loss spectra are computed in the field with free-electron and band-based response models, which are fast but miss many correlation effects. Many-body treatments exist for some oxides, but are less often checked against exact clusters.

## Where to start

- Compute the loss function of a six-site cluster at one momentum transfer, and check against exact diagonalization.
- Compare a band-based response with the cluster result, and locate the disagreement.
- Add a self-energy from a standard approximation, and check the peak energy against a metal reference.
- Run the full spectrum with the held-out parameters.

## What counts

Meeting the cluster and plasmon targets on the held-out parameters earns full credit. A simulator that matches the cluster loss function earns partial credit.
