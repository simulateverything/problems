---
id: kibble-zurek-quench-simulator
title: A simulator of Kibble-Zurek defect formation across quantum transitions
short: A simulator that predicts how many defects form when a system is slowly driven through a quantum phase transition.
field: quantum-matter
tags:
- kibble-zurek
- quench
- defect density
- quantum phase transition
- dynamics
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Experiments on quantum annealers and cold atoms could be checked against a model that gives defect counts for a given sweep speed.
target:
- metric: Defect density vs exact time evolution of a 1D transverse-field Ising chain of 20 sites, relative error over sweep rates
  goal: ≤ 5 %
- metric: Scaling exponent of defect density with sweep rate, vs the exact value for the Ising chain, absolute difference
  goal: ≤ 0.02
- metric: Wall time for a sweep of 50 rates on a 20-site chain, one 64-core CPU node
  goal: ≤ 1 h
compute: Time evolution of a chain for each sweep rate, then counting of defects in the final state. A CPU node is enough for chains of moderate size.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for time evolution of small quantum systems, useful for exact reference runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a system is pushed slowly through a quantum phase transition, it cannot follow the ground state near the critical point. It leaves behind defects, such as domain walls or excitations. The number of defects depends on the sweep rate in a power-law way, set by the universality class. This is the Kibble-Zurek picture.

The scaling is clear in theory, but finite systems, nonlinear sweeps and dissipation can shift the exponent and the prefactor. Experiments on quantum devices often see defects, but comparing them with a model needs a simulator that handles these details.

The task is a simulator that takes a model, a sweep protocol and a system size, and returns the defect density and its scaling with sweep rate. It should be checked against exact evolution on small chains and should say when the scaling regime has not been reached.

## Why it matters

Teams that run quantum annealers and cold-atom experiments use defect counts to judge how well a protocol works. A simulator that matches exact results lets them check whether their device is behaving as the model predicts.

## The benchmark

Status: **needed**.

Reference data come from exact time evolution of a 20-site transverse-field Ising chain under linear sweeps, with the exact scaling exponent known. The benchmark uses sweep protocols fixed after the simulator is frozen, and a second family of protocols kept back for the final check. The harness reports the defect density error, the exponent error, and the sweep run time on one reference node.

## What exists today

The Kibble-Zurek scaling is well understood for linear sweeps in simple models. Exact evolution for small chains is standard, and a number of studies have checked the scaling in Ising-type chains. Fast simulators for larger systems, with nonlinear protocols and dissipation, are less common and less tested.

## Where to start

- Reproduce the defect density for a 10-site Ising chain under a linear sweep.
- Extend to 20 sites, and check the scaling exponent against the known value.
- Add a nonlinear protocol, and test the defect count against exact evolution.
- Report the sizes and rates where the scaling regime is not reached.

## What counts

Meeting the defect density and exponent targets on held-out protocols earns full credit. A simulator that reproduces the linear-sweep scaling on 10 to 20 sites earns partial credit.
