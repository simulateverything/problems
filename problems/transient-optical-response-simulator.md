---
id: transient-optical-response-simulator
title: A transient optical response simulator for driven lattice models
short: A simulator that predicts how the optical properties of a material change in the first moments after a light pulse.
field: quantum-matter
tags:
- pump-probe
- transient optics
- driven lattice
- time-resolved spectroscopy
- linear response
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Experimental teams could compare a model directly with pump-probe reflectivity data, and test which interaction picture explains the signal.
target:
- metric: Transient optical conductivity vs exact diagonalization of a 12-site driven Hubbard cluster, relative error
  goal: ≤ 3 %
- metric: Wall time for a full pump-probe time scan, 200 delay times, one 64-core CPU node
  goal: ≤ 2 h
- metric: Agreement with a published model result on a second, fresh set of pulse shapes, max relative error
  goal: ≤ 5 %
compute: Time-dependent calculations on small clusters, followed by a probe response at each delay time. A few CPU cores for the reference clusters and one node for scans.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for time evolution of small quantum systems, useful for exact cluster references.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a pump-probe experiment, a strong light pulse drives a material, and a second weak pulse, the probe, measures its optical response at a set delay later. The change in reflection or absorption, traced over many delays, shows how electrons relax. Interpreting it needs a theory that gives the response for a given pulse sequence.

At present, theorists often compare simple rate models with data, or use calculations that cover only short times or only small clusters. What is missing is a simulator that takes a model Hamiltonian, a pump pulse and a probe pulse, and returns the transient optical response over the full delay range that experiments scan.

The task is a tool that does this for lattice models of correlated electrons. It should use linear response for the probe, and should handle the strong pump in a fully time-dependent way. It should output a full delay scan, with error estimates, in a form that can be set beside measured traces.

## Why it matters

Groups who run pump-probe experiments on correlated materials want to know which model explains their traces. A simulator that gives a full delay scan on a laptop-scale budget lets them test models quickly and decide which measurement to run next.

## The benchmark

Status: **needed**.

Reference data are exact time-dependent results for a 12-site driven Hubbard cluster, computed by exact diagonalization. The benchmark uses pulse shapes and cluster parameters that are fixed after the tool is frozen. A second set of pulse shapes, held back until the final run, is checked against a published model calculation. The harness reports the relative error of the optical response over the delay scan and the wall time for a full scan on one reference node.

## What exists today

Exact clusters give reliable answers for small systems but cannot reach the lattice sizes where collective effects appear. Simpler rate and Boltzmann approaches run quickly but do not capture the full optical response. Some time-dependent many-body codes produce transient spectra for lattice models, but few are built as general pump-probe tools with delay scans.

## Where to start

- Start with a non-interacting model, where the pump-probe response can be written out and checked by hand.
- Add the probe as a linear response on top of the pump-driven state, and compare with exact cluster results.
- Build the delay scan so that the pump state is computed once and reused for each delay.
- Test a second model family, and report the error on fresh pulse shapes.

## What counts

Meeting the cluster accuracy and scan-time targets earns full credit. A correct simulator for non-interacting models and for a 12-site cluster earns partial credit.
