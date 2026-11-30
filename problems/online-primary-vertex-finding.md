---
id: online-primary-vertex-finding
title: Fast primary vertex finding for a trigger at high pileup
short: Each collision point is a vertex, and this tool finds those points quickly in the trigger so that the rest of the event can be cleaned up.
field: particle
tags:
- primary vertex
- trigger
- pileup
- tracking
- real time
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Triggers could use the vertex of each collision to tell hard interactions from pileup, which would sharpen many selections at high luminosity.
target:
- metric: Fraction of hard-scatter vertices found within 100 μm of the generator truth, on fresh simulated events with 200 pileup vertices
  goal: ≥ 95 %
- metric: Fraction of events with a spurious vertex merged into a hard-scatter vertex, against the truth
  goal: ≤ 1 %
- metric: Wall time per event on one 64-core CPU node, using the tracks available to the trigger
  goal: ≤ 5 ms
compute: A CPU cluster for testing and a large simulated sample with high pileup. An attempt is a few months of engineering and testing.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking and vertexing software; its vertex finders are a reference for an online version.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Each proton-proton collision produces a vertex, which is the point where the particles start. At high luminosity many collisions happen in the same bunch crossing, so an event has many vertices, and only one or a few are the interesting ones. Knowing which tracks belong to which vertex lets a trigger tell a hard collision from the pileup around it.

Vertex finding is usually done offline with full tracks and a fit for each candidate vertex. The trigger has tracks from a simpler reconstruction, with less precise momentum, and only a few milliseconds per event. Two close vertices can be merged, and a fake vertex can be created from noise, so the trigger must choose its cut carefully.

The task is to build a vertex finder for the trigger that finds the hard-scatter vertex reliably at high pileup, and that fits the online time budget.

## Why it matters

Trigger teams use vertex information to select events and to reduce pileup before physics selections. On day one, a team could run the finder on simulated events and check how often the hard-scatter vertex is found.

## The benchmark

Status: **needed**.

Simulated events with 200 pileup vertices are generated after the code is frozen, with the trigger-level tracks saved for each event. The harness matches the found vertices to the generator truth and reports the fraction of hard-scatter vertices found and the rate of spurious merges.

Timing is measured on one 64-core CPU node.

## What exists today

Offline vertex finders are accurate and well tested, and online versions exist in several experiments for simple selections. They are less accurate at very high pileup, when vertices are close together. A trigger-level finder that meets both efficiency and merge goals at 200 pileup vertices is not yet established.

## Where to start

Build the trigger-level track sample and the truth vertices, and measure a simple clustering finder on it. Then try a method that finds peaks in the distribution of track positions along the beam line, and compare it with the simple method. Test the finder on events with different numbers of vertices, and add a step that rejects fake vertices from tracks that do not fit the vertex. Check the time per event at the highest pileup.

## What counts

A solution meets the target if it finds at least 95 % of hard-scatter vertices, merges spurious vertices in at most 1 % of events, and meets the timing goal. Partial credit is given for a finder that meets the efficiency goal at lower pileup, with the results at 200 pileup vertices reported.
