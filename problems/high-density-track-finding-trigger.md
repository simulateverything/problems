---
id: high-density-track-finding-trigger
title: Track finding at 200 pileup vertices within a trigger time budget
short: At high pileup, thousands of particle tracks cross the detector at once, and this tool finds them accurately enough to be used in a trigger decision.
field: particle
tags:
- track finding
- high pileup
- trigger
- gpu
- tracking
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Triggers could use full tracks, not only hits, at the luminosity of future runs, which would sharpen the selection of hard collisions and their decay products.
target:
- metric: Track efficiency for tracks with transverse momentum above 1 GeV, against the generator truth, on fresh simulated events with 200 pileup vertices
  goal: ≥ 97 %
- metric: Fake-track rate for the same tracks, against the generator truth
  goal: ≤ 0.5 % of reconstructed tracks
- metric: Wall time per event with 200 pileup vertices, one H100 GPU, including data transfer
  goal: ≤ 30 ms
compute: A GPU cluster for development, a large simulated sample at 200 pileup vertices, and the full detector geometry. An attempt is a year or more of work by a team.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking software that includes seeding and track finding, with a reference for the efficiency and fake-rate tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tracker records the hits left by particles as they pass through it. Track finding is the step that links hits from the same particle into a track. At high pileup, a single event can contain thousands of particles and tens of thousands of hits, and many of the possible links are close to each other. The number of wrong links grows quickly with the density of hits.

The standard method first forms short seeds from a few hits, then extends them layer by layer, and fits each candidate. This is accurate but slow, and the number of combinations rises steeply with pileup. Trigger use is harder still, because the whole chain must run within a few tens of milliseconds per event on the available hardware.

The task is to build a track finder that reaches high efficiency and a low fake rate at 200 pileup vertices, and that runs within the trigger time budget on a GPU.

## Why it matters

Tracking groups in future high-luminosity experiments need fast track finding for both the trigger and the offline reconstruction. On day one, a team could run the finder on simulated events at high pileup and compare its efficiency with its current tracking chain.

## The benchmark

Status: **needed**.

The reference is the generator truth, together with the offline Acts tracking chain run on the same events. Simulated events at 200 pileup vertices are generated with the full detector geometry, after the code is frozen. The harness matches the found tracks to the generator truth and reports the efficiency for tracks above 1 GeV, the fake rate, and the time per event on one NVIDIA H100 GPU.

## What exists today

Standard tracking chains in large experiments reach good efficiency at the pileup levels of recent runs and are accurate offline. At 200 pileup vertices, their efficiency and fake rate, and their timing, are being studied and are more demanding. GPU tracking is an active area, but a track finder that meets all three targets on a full detector at this pileup has not yet been shown in open software.

## Where to start

Begin with a seeding and track-finding chain on a simulated sample at 200 pileup vertices, and measure its efficiency, fake rate and timing. Then replace the slowest step with a GPU version, starting with seeding, and check the efficiency at each step. Use a fast track-quality selection to remove fake tracks, and tune it on a separate sample. Finally, test the full chain on a sample generated after the code is frozen.

## What counts

A solution meets the target if it meets the efficiency, fake-rate and time goals together. Partial credit is given for a GPU chain that meets the efficiency and fake-rate goals on a reduced detector, or that meets the timing goal at lower pileup, with results reported.
