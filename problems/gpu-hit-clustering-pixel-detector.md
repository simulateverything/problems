---
id: gpu-hit-clustering-pixel-detector
title: A GPU code that groups raw pixel hits into particle clusters
short: Inner detectors record many small pixel signals per passing particle, and this tool groups them into clusters that a tracking program can use.
field: particle
tags:
- pixel detector
- hit clustering
- gpu
- tracking
- reconstruction
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: The first reconstruction step in a silicon tracker could run on the same GPU as the track fit, with no copy of the raw data back to a CPU.
target:
- metric: Fraction of clusters identical to the reference cluster finder (same pixels, same position within 1 µm), on 10⁴ fresh simulated events
  goal: ≥ 99.99 %
- metric: Wall time for 10⁴ events at 200 pileup vertices, one H100 GPU, including transfer of raw hits
  goal: ≤ 1 s
- metric: Wall time for the same events on one 64-core CPU node
  goal: ≤ 20 s
compute: A GPU workstation and a set of simulated pixel hits with truth information. An attempt is a few weeks of engineering.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking software with a pixel clustering reference that a GPU version can be checked against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A silicon pixel detector is a grid of tiny sensors. When a charged particle passes through, it lights up a small group of neighbouring pixels. The first step in reconstruction is to group these pixels into clusters, and to estimate the position where the particle crossed each layer. Every later step, including the track fit, depends on these positions.

The work is simple in principle but large in volume. A high-luminosity run produces many hits per event, and a bad cluster position feeds into every track that uses it. Moving the work onto a GPU avoids copying the raw data back and forth, but the code must give the same clusters as the reference, including in the rare cases where two clusters touch.

The task is to write a GPU clustering code that matches the reference on fresh simulated events, and that is fast enough to run in the first stage of a tracking chain.

## Why it matters

Tracking software engineers in detector collaborations use this step for every event. On day one, a team could run the GPU clustering in place of its CPU step and compare the cluster lists event by event.

## The benchmark

Status: **needed**.

The reference is a standard CPU pixel clustering code, run on simulated events generated after the code is frozen, including events at 200 pileup vertices. The harness counts the clusters that agree with the reference on pixels and position, and reports the fraction matched.

Speed is measured on one NVIDIA H100 GPU, including transfer of raw hits, and on one 64-core CPU node.

## What exists today

Standard CPU clustering codes are in use in major experiments and are accurate. Several GPU clustering implementations exist within collaborations, but they are often tied to a specific detector layout. An open GPU version that matches the reference on every test event and is checked across detector layouts is not widely available.

## Where to start

Start from the reference clustering code and write a test that compares every cluster on a set of simulated events. Parallelise over detector modules, since clusters in different modules never touch. Then handle clusters that span module edges and check the rare cases where clusters touch. Once the output matches, measure the transfer time and tune memory layout. Test the code on events at several pileup levels.

## What counts

A solution meets the target if it matches the reference on at least 99.99 % of clusters and meets both timing goals. Partial credit is given for a GPU code that matches the reference exactly and misses the timing goal.
