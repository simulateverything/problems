---
id: storm-object-tracker
title: A tool that follows individual storms through model output
short: An algorithm that finds each storm in a simulation and follows it from hour to hour, so that its life cycle can be studied.
field: climate
tags:
- storm tracking
- object identification
- convection
- model output
- algorithm
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could compare the life cycles of storms in models and in observations, and test convection schemes on individual storms.
target:
- metric: Agreement of identified storm objects with a hand-labelled reference set (F1 score)
  goal: ≥ 0.9
- metric: Track error for storm centres in a hidden set of cases, against the hand-labelled tracks (mean error)
  goal: ≤ 10 km
- metric: Run time for one day of 1 km output on one 64-core CPU node
  goal: ≤ 10 min
compute: Weeks of work on a laptop. Testing needs a few CPU-hours on stored model output.
starting_points:
- name: WRF
  url: https://github.com/wrf-model/WRF
  note: Writes the kilometre-scale output that a tracker would need to test on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Storms in a model's output are a set of cloud and rain patches that appear, merge, split and fade. To study a storm's life cycle, one has to identify it at each time, decide which patch at the next time is the same storm, and keep the link. This is harder than it sounds when storms split or merge.

Most studies use hand-picked thresholds on rain or cloud top. They work for a few cases, but thresholds that suit one model may not suit another. Results depend on the choice, and comparisons between models are unreliable.

This problem asks for an open, documented tracker that finds and follows storms in kilometre-scale output. It should agree with hand-labelled storms in held-out cases and run on a day of output in minutes.

## Why it matters

Scientists who study storm life cycles, and modellers who want to test convection schemes on individual storms, would use it on day one. It would let them compare storms across models and observations on equal terms.

## The benchmark

Status: **needed**.

The reference is a set of model output cases with storms labelled by hand, following a fixed labelling guide. The benchmark keepers hold back a hidden set of cases, which are labelled after the tracker is frozen. The harness reports the object agreement score, the track error and the run time on one 64-core CPU node.

## What exists today

Several open tracking codes exist and are used in convection studies. They rely on thresholds and simple overlap rules, and they can lose storms that split or merge. Results differ between codes for the same output. A standard test set for storm tracking is not widely used.

## Where to start

Label a small set of model output by hand, with clear rules for splits and merges. Start with a threshold on rain rate and an overlap rule between consecutive times. Add a rule for splits and merges, and measure the F1 score on your labels. Use a fixed threshold and check how sensitive the results are to it.

## What counts

Meets the target if all three lines pass on the hidden set. Partial credit for a tracker that passes the agreement line on one model's output but not on another's, or one that is accurate but misses the run time by up to three times.
