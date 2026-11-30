---
id: gpu-dipole-parton-shower
title: GPU-vectorized dipole parton shower for batches of events
short: A parton shower that runs on GPUs, adding gluon emissions to many collision events at once while matching a reference shower's results.
field: particle
tags:
- parton-shower
- gpu
- event-generation
- dipole-shower
- vectorization
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Showering would stop being the slow step in event generation, so large simulated samples could be produced on the same hardware as detector simulation.
target:
- metric: Distributions of jet multiplicity and jet transverse momentum from the shower against a reference shower with the same settings, χ² per bin over 20 bins, 10⁶ events
  goal: ≤ 1.1× reference
- metric: Throughput for showering 10⁶ hard events of Drell-Yan plus jets, one H100 GPU, against the reference on one 64-core CPU node
  goal: ≥ 20× the reference
- metric: Conservation of momentum and colour after showering, violation per event
  goal: ≤ 10⁻⁸ GeV
compute: Showering a few million events per validation run. Development runs are on a single GPU.
starting_points:
- name: Pythia
  url: https://pythia.org
  note: Established parton shower and event generator to use as the reference.
- name: Sherpa
  url: https://sherpa-team.gitlab.io
  note: Event generator with a dipole shower that is well documented.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A parton shower takes a hard collision, in which a few partons come out with high energy, and adds the many soft and collinear gluon emissions that follow. These emissions are what turn a clean calculation into an event that looks like data. Showers run as a sequence of random branchings, each with a probability set by the splitting functions and the coupling, so each event needs many small steps.

Showering is one of the most expensive parts of event generation, and it is done almost entirely on CPUs. Its steps depend on the history of each event, which makes it hard to vectorize, and the bookkeeping of colour and momentum is more complex than the physics itself.

The ask is a shower that runs on GPUs over batches of events, reproduces a reference shower's distributions within the stated χ², and conserves momentum and colour to high precision.

## Why it matters

Every collider analysis that compares data with simulation uses showered events. Faster showers reduce the cost of the largest simulated samples, and they let groups run more systematic variations for the same budget.

## The benchmark

Status: **needed**.

The reference is an established shower with the same hard events, coupling and settings. The held-out part is a set of hard processes not used in development, such as a vector boson plus jets sample, with events generated after the shower is frozen. The harness compares distributions of jet multiplicity and jet transverse momentum, checks momentum and colour conservation, and times 10⁶ events on one H100 GPU and one 64-core CPU node.

## What exists today

Dipole and virtuality-ordered showers are standard in the main generators, and they are well tested against data. Their CPU implementations are highly optimized. Vectorized and GPU ports exist as research prototypes for some pieces, but a full GPU shower that matches the reference over a range of processes is not yet available in a widely used form.

## Where to start

Port the emission step of a simple final-state dipole shower for an e⁺e⁻ to two-jet process to the GPU. Compare the thrust and jet-rate distributions with the reference. Add initial-state radiation for Drell-Yan, then the batching over events. Measure the throughput as a function of batch size, and check conservation at each step.

## What counts

The shower meets the target if its distributions match the reference within the stated χ², with the throughput and conservation met on the held-out process. Partial credit goes to a GPU final-state shower that matches e⁺e⁻ distributions, and to a batched initial-state shower with a stated speed-up on a single process.
