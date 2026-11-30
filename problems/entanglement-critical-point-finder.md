---
id: entanglement-critical-point-finder
title: A tool that finds critical points from entanglement scaling
short: A tool that locates a quantum phase transition from how entanglement grows with system size, instead of from one observable.
field: quantum-matter
tags:
- entanglement entropy
- critical point
- scaling
- quantum phase transition
- finite size
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Phase boundaries of models with no obvious order parameter could be located with a single, shared method.
target:
- metric: Critical coupling of the 1D transverse-field Ising chain vs the exact value, relative error
  goal: ≤ 0.3 %
- metric: Critical coupling of a second model with no order parameter, vs a converged reference, relative error
  goal: ≤ 2 %
- metric: Wall time for an analysis of 40 system sizes from precomputed data, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Scaling fits to entanglement entropies for many sizes, from precomputed data. The data generation is the costly part, and is outside this task.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open tools for the scaling fits.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some quantum phase transitions have no simple order parameter that changes sharply at the critical point. In those cases, entanglement can still tell the phases apart. At a critical point, the entanglement entropy of a region grows with the logarithm of the system size, with a prefactor set by the universality class. Away from the critical point, the growth saturates.

The method has been used in some models, but the way the prefactor is extracted, and the treatment of finite-size corrections, vary between studies. This makes it hard to compare results or trust a location with no error bar.

The task is a tool that takes entanglement data for a range of sizes and couplings, finds where the scaling changes, and reports the critical coupling with an error bar. It should be checked on the exactly solved Ising chain and on a second model.

## Why it matters

Researchers who study models with exotic phases, where no order parameter is known, use entanglement to find their phase boundaries. A tested tool would give them a location they can trust.

## The benchmark

Status: **needed**.

Reference data come from the exact entanglement scaling of the one-dimensional transverse-field Ising chain, and from a converged reference for a second model. The benchmark uses coupling ranges fixed after the tool is frozen, and a second model kept back for the final check. The harness reports the critical coupling error, the error bar coverage on the Ising chain, and the analysis time on one reference laptop.

## What exists today

The entanglement scaling method is used in several codes, and it works well for the Ising chain. Its application to other models depends on how the prefactor and the corrections are handled, and error bars are often missing. A common, tested analysis tool is not standard.

## Where to start

- Reproduce the critical coupling of the Ising chain from exact entanglement data.
- Add a fit for the prefactor and the finite-size corrections, and report the error bar.
- Apply the same tool to a second model with a converged reference.
- Document the cases where the entanglement signal is too weak to locate the transition.

## What counts

Meeting the Ising and second-model targets earns full credit. A tool that recovers the Ising critical coupling with an error bar earns partial credit.
