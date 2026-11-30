---
id: diagrammatic-monte-carlo-fermi-polaron
title: Diagrammatic Monte Carlo for the Fermi polaron
short: A diagrammatic Monte Carlo code for one impurity particle immersed in a Fermi sea, where exact series terms are summed by sampling.
field: quantum-matter
tags:
- diagrammatic-monte-carlo
- fermi-polaron
- fermi-gas
- series
- stochastic
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Cold-atom and many-body theorists could predict polaron energies and quasiparticle weights to the precision that ultracold-gas experiments now reach.
target:
- metric: Polaron energy at a fixed interaction strength in a three-dimensional two-component Fermi gas, against a converged reference, relative error
  goal: ≤ 1%
- metric: Quasiparticle weight at the same interaction strength, against the same reference, absolute error
  goal: ≤ 0.01
- metric: Wall time for one polaron energy to 0.1% statistical error, one 64-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per interaction point on one node. Higher orders in the series cost much more.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Fermi polaron is a single impurity particle placed in a sea of fermions. Its energy and weight tell us how strongly the impurity is dressed by the sea. Series expansions give exact terms in the interaction, but the number of diagrams grows fast, and the sum does not converge well at strong coupling.

Diagrammatic Monte Carlo samples the diagrams directly. It can reach higher orders than explicit expansion, but the sampling must treat signs and cancellations carefully. The method has been applied to this problem, with results that depend on the order reached and on the way the diagrams are grouped.

The task is to build a diagrammatic Monte Carlo code for the Fermi polaron that reaches a converged result at a fixed interaction strength. It must match a trusted reference at the held-out couplings.

## Why it matters

Cold-atom physicists comparing measured polaron spectra with theory would use it on day one to get a reference value for an impurity in a Fermi gas that they can compare with experiment.

## The benchmark

Status: **needed**.

A converged reference for the polaron energy and quasiparticle weight comes from a published high-order calculation and an independent Monte Carlo method at the same couplings. The benchmark keepers choose held-out interaction strengths after the code is frozen, and a second group runs the same couplings with their own code. Reference hardware is one 64-core CPU node. The harness reports the energy error, the weight error and the run time.

## What exists today

Diagrammatic Monte Carlo has produced high-precision polaron results in the literature, and several other methods give consistent answers at weak and moderate coupling. The strong-coupling regime is harder to reach, and few open codes are set up for this problem.

## Where to start

Reproduce the second-order polaron energy from the exact series, and check the sampling against it. Add higher diagram orders one at a time, and check that each order agrees with the previous one within the sampling error. Measure the quasiparticle weight. Then run the held-out couplings and compare with the reference.

## What counts

Meets the target if the energy, weight and time lines hold on held-out couplings. Partial credit goes to agreement with the second-order exact result and to a converged energy at one coupling within 1%.
