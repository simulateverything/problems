---
id: flock-collective-motion-model-tracking
title: Model of group animal movement fitted to tracking data
short: A simulator of how animals move together in groups, calibrated to real tracks and able to predict how a group responds to a disturbance.
field: populations
tags:
- collective-behaviour
- animal-movement
- tracking
- agent-based
- ecology
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Wildlife teams could simulate how a herd or school would react to a road, a boat or a predator, and plan routes or barriers before building them.
target:
- metric: 'Agreement with held-out tracks of one species: distance between simulated and observed individual velocity and heading distributions (Wasserstein distance), relative to the observed spread'
  goal: ≤ 0.2
- metric: 'Accuracy of predicted group spread after a disturbance, against held-out disturbance recordings: mean absolute error in group radius over a 60-second window'
  goal: ≤ 15%
- metric: Wall time for 1,000 simulated groups of 200 individuals, each for a 10-minute window of motion, one 16-core CPU node
  goal: ≤ 20 min
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: Mostly CPU work for the simulations, with one GPU useful for fitting. The data are video or GPS tracks from published studies, which need storage and careful preprocessing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many animals move in groups. Flocks of birds, schools of fish and herds of mammals turn, speed up and slow down together, and they respond to predators and to each other. Simple rules, such as keeping close to neighbours and matching their direction, can reproduce some of this. Real groups, however, depend on species, habitat and each animal's sensing range, so a model fitted to one group often fails on another.

Building a good model is hard for three reasons. Tracking data are noisy and incomplete, identities get swapped, and the patterns that matter appear only at the scale of a whole group. Checking a model needs data that the fit has never seen, including recordings of how groups respond to disturbances.

The problem asks for a group-movement model that reproduces the motion of held-out tracks of one species and predicts how a group spreads after a disturbance, and that is fast enough to run many scenarios for a planning study.

## Why it matters

Wildlife managers and transport planners need to know how animal groups will react to roads, boats or new structures. On day one, a planner would simulate the expected response of a group near a proposed crossing, compare it across two designs, and pick the one with less disruption for the next site review.

## The benchmark

Status: **needed**.

The benchmark uses published tracking datasets for one bird species and one fish species, recorded with GPS, video or acoustic tags, plus disturbance recordings from the same studies. The benchmark keepers hold back a set of tracks and disturbance events, released only after the code is frozen. Scores compare speed and heading distributions and the spread of groups after disturbances. The harness reports wall time on one 16-core CPU node for 1,000 simulated groups.

## What exists today

Boids-style models and their successors, including force-based and self-propelled particle models, are common in research. They reproduce some group patterns and are quick to run. Models fitted to real tracks are rarer, and they are usually tested on the species they were built for. Checks against recorded responses to disturbances are rare, which makes predictions for planning hard to trust.

## Where to start

Start with a self-propelled particle model with alignment and attraction terms, and fit its parameters to a training set of tracks, keeping a separate set back for scoring. Check the speed and heading distributions first, since they are easy to score. Then add a disturbance term and score it on recorded responses. Clean the tracks carefully, and check for identity swaps before fitting. Use simulation-based fitting if the likelihood is hard to write down.

## What counts

Meeting the speed-distribution, disturbance and runtime lines earns full credit. Partial credit goes to a model that reproduces undisturbed motion for one species but misses disturbance responses, or that matches the disturbance line on a single recorded event.
