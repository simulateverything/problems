---
id: secondary-vertex-finder-dense-jets
title: Finding displaced decay vertices inside dense jets
short: Some heavy particles fly a short distance before decaying, and this tool finds the point where that decay happens inside a busy jet.
field: particle
tags:
- secondary vertex
- vertex finding
- jets
- tracking
- collider
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Searches for long-lived particles and the tagging of heavy flavor jets could use precise decay points in every event, not only in the cleanest cases.
target:
- metric: Resolution of the decay point position against the generator truth, in simulated events with 200 pileup vertices, for vertices from bottom-hadron decays
  goal: ≤ 100 μm
- metric: Fraction of true secondary vertices found, with at least two correctly assigned tracks, on fresh simulated jets
  goal: ≥ 90 %
- metric: Wall time for 10⁵ jets of about 20 tracks each, one 64-core CPU node
  goal: ≤ 60 s
compute: A workstation and a large set of simulated jets with known decay points. An attempt is a few months of engineering and testing.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking and vertexing software that a new vertex finder could be tested against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some particles, including many containing bottom and charm quarks, live long enough to fly a few millimetres before they decay. The decay point is called a secondary vertex, and it lies apart from the main collision point. Finding these points is one of the most useful ways to recognise heavy-flavor jets, and to search for particles that decay far from the collision.

The problem gets harder inside a dense jet, where many tracks start close together, and at high pileup, where tracks from other collisions add to the clutter. Fitting the tracks into a common decay point is sensitive to small errors in the track parameters, and a wrong track can pull the fitted point far from the truth.

The task is to build a secondary vertex finder that locates decay points accurately inside dense jets at high pileup, and that runs fast enough for the full set of jets in an event.

## Why it matters

Heavy-flavor physicists use secondary vertices to tag jets and to find long-lived particles. On day one, a group could run the new finder on its simulated jets and compare the number of correctly found vertices with its current tool.

## The benchmark

Status: **needed**.

The reference is a set of simulated jets generated with known decay points, including high-pileup events, generated after the code is frozen. The harness compares the fitted vertex position with the generator truth, and counts the fraction of true secondary vertices that are found with correctly assigned tracks.

Speed is measured on one 64-core CPU node for 10⁵ jets of about 20 tracks each.

## What exists today

Current secondary vertex finders in large experiments work well in the tracking detectors they were designed for. They are accurate for simple topologies, and their resolution degrades in very dense jets and at high pileup. Research into faster and more robust finders is active, and a finder that keeps its resolution in the densest jets is not yet established.

## Where to start

Build a simulated jet sample with known decay points and measure the resolution of a standard vertex fitter on it. Then find where the fit fails, typically in dense jets or with wrongly assigned tracks. Try a robust fit that down-weights outlying tracks, and a track-assignment step that uses the track impact parameters. Check the timing on a large sample, and test the finder on a sample generated after the code is frozen.

## What counts

A solution meets the target if its decay point resolution is at most 100 μm, its efficiency is at least 90 %, and it meets the speed goal. Partial credit is given for a finder that meets the resolution goal on simple jets, with its performance in dense jets reported.
