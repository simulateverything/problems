---
id: gpu-monte-carlo-core-keff
title: GPU Monte Carlo neutron transport for full reactor core criticality
short: A fast simulator that tracks neutrons through a whole reactor core on a graphics card, to find whether the core sustains its chain reaction.
field: nuclear
tags:
- neutronics
- monte-carlo
- criticality
- gpu
- reactor-core
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Reactor designers could run full-core Monte Carlo checks on each design change within a working day, instead of waiting days on a cluster.
target:
- metric: Effective multiplication factor vs measured values for 40 blind criticality benchmark assemblies, mean absolute error (pcm)
  goal: ≤ 100 pcm
- metric: Power distribution in a full-core test model vs a reference Monte Carlo run, maximum relative error in assembly power
  goal: ≤ 2 %
- metric: Wall time for a full-core eigenvalue run to 10 pcm statistical uncertainty, one H100 GPU
  goal: ≤ 4 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Billions of neutron histories for a full core to reach the required statistics. Hours on one GPU, or days on a large CPU cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A reactor core works only if, on average, each fission sets off exactly one more fission. The factor that describes this is the effective multiplication factor. Monte Carlo codes find it by tracking many neutrons one at a time through the geometry, and they are accurate but slow for a full core with fine detail. Graphics cards can follow many neutrons at once, but the data structures and tallies are hard to port. The ask is an open code that runs full-core eigenvalue calculations on one GPU, matches measured criticality benchmarks, and gives a power distribution close to a reference run.

## Why it matters

Reactor designers check each core layout with neutron transport before a fuel loading. On day one, a designer runs the code on a proposed layout and reads the multiplication factor and the power map.

## The benchmark

Status: **needed**.

Reference values come from measured critical experiments in the International Criticality Safety Benchmark Evaluation Project, and from a reference Monte Carlo run on a full-core test model. Forty benchmark assemblies form a blind, held-out set kept by benchmark keepers, with measured values the author does not see. The harness compares the multiplication factor on that set, the power map on the test model, and times the full-core run on one H100 GPU.

## What exists today

Open Monte Carlo codes such as OpenMC run full-core calculations on large CPU clusters and are widely used. GPU ports exist in research versions, but they handle the full range of geometry and tally options less completely. The per-run cost on a single GPU for a full core is still high for routine design loops.

## Where to start

Port the geometry tracking and the collision physics of a simple two-dimensional pin cell to a GPU, and check it against a CPU reference. Then add a three-dimensional assembly, and compare the multiplication factor on the benchmark assemblies. Add tallies for the power map last, since they are the hardest part to port cleanly.

## What counts

Meeting the target means passing all four lines on the blind assemblies and the test model. Partial credit goes to a GPU code that reproduces the multiplication factor within 200 pcm on the blind assemblies and gives a correct power map for a pin-cell model.
