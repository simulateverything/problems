---
id: pyrochlore-series-expansion-spectra
title: A series expansion code for pyrochlore magnon spectra
short: A series expansion code that predicts the excitation spectrum of pyrochlore magnets in the infinite-lattice limit, for comparison with neutron scattering.
field: quantum-matter
tags:
- series-expansion
- pyrochlore
- excitation-spectrum
- neutron-scattering
- frustrated-magnets
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could fit neutron scattering data on pyrochlore materials with a model whose spectrum is accurate beyond simple spin-wave theory.
target:
- metric: Single-magnon energies at the Brillouin-zone points on the Heisenberg pyrochlore model, against a converged reference, relative error
  goal: ≤ 1%
- metric: Ground-state energy per site, against a converged reference at the same order, absolute error
  goal: ≤ 10⁻⁴ J
- metric: Wall time for one spectrum at order 10 in the expansion, one 16-core CPU node
  goal: ≤ 2 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes to hours on a laptop CPU for each model point. The highest orders need a node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Pyrochlore magnets are built from corner-sharing tetrahedra of spins. Their frustration keeps the spins from ordering, and the excitations they do have are often broad and hard to interpret. Neutron scattering measures these excitations, and the models used to fit them need to be accurate beyond simple spin-wave theory.

Series expansions give results in the infinite-lattice limit by summing perturbation terms in a small parameter. The number of terms grows fast with the order, and the series can converge slowly near a phase boundary. Careful handling of the terms is needed to get reliable spectra.

The task is to write a series expansion code for the pyrochlore Heisenberg model and its extensions that gives single-magnon energies and the ground-state energy, with error estimates from the convergence in order.

## Why it matters

Experimentalists fitting neutron data on pyrochlore compounds would use it on day one to test whether a proposed exchange model reproduces the measured excitations, before they commit to a full theory fit.

## The benchmark

Status: **needed**.

Converged reference spectra for the Heisenberg pyrochlore model come from published high-order series or from an independent code, and are compared at the same order. The benchmark keepers choose held-out exchange parameters after the code is frozen, and the reference values come from the independent code. Reference hardware is one 16-core CPU node. The harness reports the magnon errors, the energy error and the run time.

## What exists today

Series expansions for pyrochlore magnets have been used in the research literature, and they give accurate spectra for the Heisenberg model at high order. Open codes that take general exchange parameters and report convergence in order are limited. Spin-wave theory is simpler but misses the strong quantum effects in these models.

## Where to start

Reproduce the ground-state energy of the Heisenberg pyrochlore model at low order, and compare with a published value. Add the single-magnon calculation and check the energies at the high-symmetry points. Raise the order and track convergence. Then add a second exchange term and compare with the independent code on the held-out parameters.

## What counts

Meets the target if the magnon, energy and time lines hold on held-out parameters. Partial credit goes to a ground-state energy that matches the reference at a fixed order and to magnon energies within 5% at order 6.
