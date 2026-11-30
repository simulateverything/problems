---
id: time-aware-pileup-vertex-assignment
title: Pileup removal that uses particle timing as well as position
short: Some detectors can time particles to within tens of picoseconds, and this tool uses that timing to tell apart particles from different collisions.
field: particle
tags:
- pileup
- timing detector
- vertex assignment
- collider
- 4d reconstruction
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Pileup could be separated by time as well as space, which would keep jet and lepton measurements clean in future runs where the number of collisions per crossing is very high.
target:
- metric: Fraction of charged particles assigned to the correct collision vertex, in simulated events with 200 pileup vertices and a timing layer of 30 ps resolution
  goal: ≥ 97 %
- metric: Jet energy resolution at 50 GeV, in the same simulated events, against the no-pileup truth
  goal: ≤ 12 %
- metric: Wall time per event with 200 pileup vertices, one 64-core CPU node
  goal: ≤ 30 ms
compute: A cluster with many CPU nodes, plus a large simulated sample that models a timing detector. An attempt is a year or more of work by a small team, mainly in building and checking the simulated timing model.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: An open tracking toolkit with detector geometry and vertexing code, which a timing-based method could build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Modern detectors are adding layers that record the time at which a particle passes through, with precision of tens of picoseconds. Until now, pileup has been separated using only positions. When many collisions overlap within a short window, the positions of particles from different collisions can be close together, and the vertex assignment becomes ambiguous.

Timing adds a fourth coordinate. If two particles pass through the detector at clearly different times, they probably came from different collisions. Combining space and time is a 4D problem, and the timing errors, the detector layout and the density of collisions all interact. Simple cuts on time help but do not solve the problem at the highest pileup.

The task is to build a vertex assignment method that uses space and time together, and that keeps the jet energy resolution close to the no-pileup case in simulated events with a realistic timing detector.

## Why it matters

Experiments designing future detectors need to know whether timing layers are worth their cost. On day one, a design team could feed a timing model into the method and see how much pileup it removes compared with a layout that has no timing layer.

## The benchmark

Status: **needed**.

Simulated events are generated with the same hard-scatter events at several pileup levels, with and without pileup, and the timing layer is modelled with a fixed resolution. The harness compares the assigned vertices with the true ones, and the jet energies with the no-pileup truth. The sample is generated after the code is frozen.

Speed is measured on one 64-core CPU node for events with 200 pileup vertices.

## What exists today

Some detector studies have shown that timing information helps separate pileup, and several groups have built basic time cuts and combined space-time algorithms for simulated studies. These methods are not yet proven on large data sets with real timing detectors. A fast, general 4D vertex assignment that is tested across several timing resolutions is not established.

## Where to start

Begin by building the simulated timing model, with a fixed time resolution per particle, and measure how well position alone performs on the same events. Then add a time cut and look at where it fails. Next, try a clustering or fitting method that uses space and time together, and check it at several timing resolutions. A useful first milestone is an assignment method that beats position alone at one timing resolution, followed by tests at the others.

## What counts

A solution meets the target if it meets the assignment, resolution and timing goals at the stated timing resolution. Partial credit is given for a method that improves vertex assignment over position alone at any timing resolution, with the results reported.
