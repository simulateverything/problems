---
id: size-transferable-neural-lattice-wavefunction
title: A neural wavefunction that transfers across lattice sizes
short: A neural wavefunction for lattice electrons that is trained on small systems and gives accurate answers on much larger ones without full retraining.
field: quantum-matter
tags:
- neural quantum states
- transfer learning
- lattice electrons
- scaling
- variational
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: A network trained once on small clusters could give ground states on large lattices, which would make phase scans much cheaper.
target:
- metric: Energy per site vs a converged reference on 10 × 10 lattices, after transfer from 4 × 4 training, relative error
  goal: ≤ 1 %
- metric: Energy per site vs exact diagonalization on a 4 × 4 held-out parameter set, relative error
  goal: ≤ 0.5 %
- metric: Cost of transfer, GPU hours on one H100 for a 10 × 10 lattice, compared to training from scratch
  goal: ≤ 20 % of the from-scratch cost
compute: Training on small lattices, then a short fine-tuning run on each larger one. Several GPUs may be needed for the largest lattices.
starting_points:
- name: NetKet
  url: https://www.netket.org
  note: Open library for neural quantum states, a base for transfer experiments.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neural quantum states become expensive to train as the lattice grows, because the number of parameters and the sampling both increase. Physicists would like a network that learns a rule for how the electrons behave, and can then be reused on larger lattices with only a little extra training.

Transfer across sizes is not automatic. A network built for one lattice may not represent the correlations of a larger one, and errors can grow with the number of sites. The method must therefore show that its energy per site stays accurate when the size is increased.

The task is a neural wavefunction, built with translation and lattice symmetry, that is trained on small lattices and transferred to larger ones. It must agree with a converged reference on lattices far larger than the training set, and the saving in cost must be measured.

## Why it matters

Physicists who scan phase diagrams of lattice electron models need many ground states. A transferable network would reduce the cost of each state, and make larger lattices part of routine scans.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of 4 by 4 lattices, and from a converged reference method on 10 by 10 lattices. The benchmark uses parameter values fixed after the method is frozen, and a second set of parameters held back for the final check. The harness reports the energy per site error on each size, and the transfer cost as a fraction of training from scratch on one reference GPU.

## What exists today

Neural quantum states are trained afresh for each system in most published work, which is costly for large lattices. Some transfer experiments have been reported, with mixed results on accuracy. Converged references for 10 by 10 lattices exist only for a few models, which limits how far such tests can go.

## Where to start

- Train a symmetric network on a 4 by 4 lattice, and check against exact diagonalization.
- Transfer to a 6 by 6 lattice, and measure the error against a converged reference.
- Fine-tune on the larger lattice, and record the GPU cost.
- Test on 10 by 10 with the held-out parameters.

## What counts

Meeting the transfer error and cost targets on held-out parameters earns full credit. A transfer that works to 6 by 6 with an honest error report earns partial credit.
