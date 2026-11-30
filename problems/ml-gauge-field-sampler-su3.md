---
id: ml-gauge-field-sampler-su3
title: Machine-learned sampler for SU(3) gauge configurations
short: A learned proposal that generates lattice QCD gauge field snapshots faster than standard molecular dynamics, while keeping the physics exact.
field: particle
tags:
- lattice-qcd
- normalizing-flows
- gauge-theory
- monte-carlo
- machine-learning
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Groups could produce the large ensembles that strong-force calculations need for a fraction of the cost, and reach finer lattice spacings than today allows.
target:
- metric: Integrated autocorrelation time of the topological charge, relative to HMC on the same 4D SU(3) pure-gauge lattice, one H100 GPU
  goal: ≥ 10× shorter
- metric: 'Exactness: relative error of reweighted plaquette and Wilson loop averages against an HMC reference run'
  goal: ≤ 0.1%
- metric: Wall time to produce 1000 independent configurations on a 32⁴ lattice, one H100 GPU
  goal: ≤ 24 h
compute: Training uses reference configurations from standard HMC, then sampling runs on GPUs. Cost grows steeply with lattice volume, so early work sits on small lattices.
starting_points:
- name: QUDA
  url: https://github.com/lattice/quda
  note: Fast GPU lattice QCD library with solvers and gauge updates to benchmark against.
- name: Grid
  url: https://github.com/paboyle/Grid
  note: Lattice QCD code with HMC and tools for generating ensembles.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lattice QCD computes the strong force from first principles by sampling gauge fields. These are the background configurations that gluons live in, stored on a grid of points in spacetime. The standard method, hybrid Monte Carlo, moves through these configurations slowly. Successive snapshots are strongly correlated, and some quantities, such as the topological charge, get stuck in one sector as the lattice spacing is made small.

Normalizing flows and related generative models can propose new configurations in one step, using a learned map that is invertible and whose density can be computed exactly. Each proposal is then accepted or rejected so that the sampling stays exact. The hard part is building a map that respects the gauge symmetry of SU(3) and still works on large lattices without the acceptance rate collapsing.

The ask is a sampler that gives much shorter autocorrelation times for the topological charge and plaquette than HMC on the same ensemble, while staying exact in the sense that reweighting gives unbiased averages.

## Why it matters

Groups that compute hadron masses, decay constants and matrix elements use these configurations as the input to nearly every number they publish. A faster sampler would let them reach finer lattice spacings and larger volumes with the same allocation, and it would shorten the time from a new idea to a usable ensemble.

## The benchmark

Status: **needed**.

Reference ensembles come from standard HMC runs with documented gauge actions, such as the Wilson or Lüscher-Weisz actions, on lattices where prior results fix the expected observables. The held-out part is a set of fresh HMC runs with seeds chosen after the sampler code is frozen. The harness compares topological charge histograms, plaquette and Wilson loop averages, and autocorrelation times. Reference hardware is one H100 GPU. Exactness is checked by reweighting, and speed is measured as wall time per effectively independent configuration.

## What exists today

Hybrid Monte Carlo, run through codes such as Grid and QUDA-based workflows, is the standard and works well at moderate lattice spacing. Flow-based and other learned samplers have been shown to work on small two-dimensional and four-dimensional test theories, and on pure-gauge SU(3) at small volumes. Scaling to fine lattices with dynamical quarks is not yet solved, and the gains shrink as volume grows. Most production groups still use HMC.

## Where to start

Begin with a two-dimensional U(1) or SU(2) toy model where the exact answer is known, then move to 4D SU(3) pure gauge on small lattices. Use gauge-equivariant layers so the flow respects local symmetry by design. Measure the autocorrelation time of the topological charge against HMC from the first run, since that is where the gain should appear. Keep an exact accept-reject step so the bias stays zero, and report the acceptance rate as a function of volume. Compare against Grid or QUDA HMC on identical hardware.

## What counts

A sampler meets the target if it is exact within the reweighting tolerance and gives the autocorrelation gain at the stated volume. Partial credit goes to exact samplers on two-dimensional or four-dimensional toy theories, and to correct, stable acceptance rates on small SU(3) lattices.
