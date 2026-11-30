---
id: full-event-reconstruction-trigger-budget
title: Full collision event reconstruction within a fixed trigger budget
short: 'This is the big goal: rebuild every particle in a collision, from raw detector signals to final objects, fast enough to run in the online system.'
field: particle
tags:
- event reconstruction
- trigger
- gpu
- full detector
- real time
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Experiments could make their final physics decisions online, on the full reconstructed event, and so record far more of the data that matters.
target:
- metric: Particle-level efficiency and fake rate for charged tracks above 1 GeV and for jets above 30 GeV, against the generator truth, on fresh simulated events with 200 pileup vertices
  goal: within 5 % of the offline reconstruction on each
- metric: Jet energy resolution at 50 GeV, against the offline reconstruction on the same events
  goal: within 10 % of the offline value
- metric: Wall time per event at 200 pileup vertices, on a farm of 100 H100 GPUs
  goal: ≤ 10 ms per event
compute: A GPU farm for development and testing, a full detector geometry, and large simulated samples at the highest pileup. An attempt is a multi-year effort by a large team.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking software that could form the tracking part of a full-event chain.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A collision produces many particles, and the detector records them as raw signals in trackers, calorimeters and muon systems. Full reconstruction turns these signals into tracks, clusters, vertices, jets and leptons. It is one of the most computing-heavy parts of an experiment, and it is run offline, after the data is recorded.

Doing the whole reconstruction inside the online system would let experiments keep more physics, because the decision can be made on the full event rather than on a few objects. The difficulty is that every step must finish within a strict time budget, while the reconstruction at high pileup is very large. Each step is hard on its own, and the steps are linked, so errors in one step spread to the others.

The task is to build a full event reconstruction that runs within a fixed time per event on a GPU farm, and that matches the offline reconstruction closely enough to make the same physics decisions.

## Why it matters

Trigger and computing teams would use a full online reconstruction to make decisions on complete events. On day one, a team could run the chain on simulated high-pileup events and compare its objects with the offline ones.

## The benchmark

Status: **needed**.

Simulated events at 200 pileup vertices are generated with the full detector geometry, after the code is frozen. The harness compares tracks, vertices and jets with the offline reconstruction and the generator truth, and reports the efficiency, fake rate and jet energy resolution. Timing is measured per event on a farm of 100 GPUs of a current data-centre class.

## What exists today

Offline reconstruction in large experiments is accurate, and it runs on large CPU and increasingly on GPU farms, but after the data is recorded. Online reconstruction of full events is run in part in some experiments, with simplified objects. A full chain at the highest pileup, matched closely to offline and within the online time budget, is a long-term goal that no open code has reached.

## Where to start

Choose a reduced detector and a simulated sample with moderate pileup, and build the full chain end to end: clustering, tracking, vertexing, and jet finding. Measure each step's time and its difference from the offline reconstruction. Replace the slowest steps with GPU versions, keeping the per-step checks. Once the chain works on the reduced detector, extend it to the full geometry and to higher pileup.

## What counts

A solution meets the target if its objects match the offline reconstruction within the stated margins and it meets the timing goal at 200 pileup vertices. Partial credit is given for a chain that meets the timing goal and the efficiency goal on a reduced detector, or at lower pileup, with the results reported.
