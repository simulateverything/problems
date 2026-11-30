---
id: gpu-anti-kt-jet-clustering
title: A GPU jet clustering code that matches the standard reference
short: Particle detectors record sprays of particles called jets, and this tool groups them into jets fast enough to run on every collision.
field: particle
tags:
- jet clustering
- anti-kt
- gpu
- trigger
- collider
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Trigger and offline groups could cluster jets on GPUs in the same job as the rest of their event processing, instead of shipping events to a CPU farm first.
target:
- metric: Fraction of jets identical (same constituents, within float precision) to the FastJet anti-kt reference, on 10⁴ fresh simulated events
  goal: ≥ 99.99 %
- metric: Wall time for 10⁴ events of about 200 particles each, one H100 GPU, including data transfer
  goal: ≤ 0.2 s
- metric: Wall time for the same events on one 64-core CPU node, using the code's CPU path
  goal: ≤ 2 s
compute: A development machine with one modern GPU and a few hundred gigabytes of simulated events. An attempt is a few weeks of engineering and a few GPU-hours of testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two protons collide at a collider, the particles produced often form narrow sprays called jets. Physicists need to know which particles belong to which jet. The standard rule for this is called anti-kt clustering. It compares every pair of particles and merges the closest ones step by step. The reference code for it is correct but was written for CPUs and processes events one at a time.

A trigger is the fast filter that decides which collisions are saved. It has a strict time budget per event, and jet clustering is one of the slower steps inside it. Some trigger systems would like to cluster on graphics processors, where thousands of pairs can be compared at once. The hard part is doing this with exactly the same answers as the reference, including in the rare cases where two distances are almost equal.

The task is to build a GPU code for anti-kt clustering that gives the same jets as the reference on fresh simulated events, and that is fast enough to be useful inside a trigger.

## Why it matters

Trigger and reconstruction software engineers use this to speed up event selection. Physicists running large simulation campaigns would use it to recluster events quickly while testing new jet definitions. On day one, a team could replace a CPU step in its pipeline with the GPU version and compare the outputs jet by jet.

## The benchmark

Status: **needed**.

The reference is the FastJet anti-kt implementation, run on a fixed set of simulated proton-proton events that are generated after the code is frozen, so the code cannot be tuned to them. The harness counts how many jets agree with the reference, comparing constituent lists and the summed four-momentum to a fixed tolerance.

Speed is measured on one NVIDIA H100 GPU for the GPU path, and on one 64-core CPU node for the CPU path, using the same event sample for both.

## What exists today

FastJet is the standard and is correct, and it has been used on collider data for many years. It runs on CPUs. Other groups have built GPU clustering codes for the simpler kt-type algorithms, and the anti-kt algorithm is harder to parallelise because each merge depends on the previous one. Public GPU versions for anti-kt that match the reference on every event are not widely used in production, so the gap between an exact GPU anti-kt and the CPU reference is still open.

## Where to start

Begin with the FastJet anti-kt code as the reference and write a test harness that checks agreement event by event before optimising anything. Next, look at algorithms that find nearest neighbours in parallel, such as grid or tile-based search, and check how often ties and near-ties appear in the test events. A useful first milestone is a GPU code that matches the reference exactly on a small sample of events. After that, tune the memory layout and transfer pattern for the time budget, and test the code on events with several different pileup levels.

## What counts

A solution meets the target if it matches the reference on at least 99.99 % of jets and meets both timing goals. Partial credit is given for an exact GPU result that is slower than the target, and for a fast result that matches on 99 % or more of jets, reported with the failure cases.
