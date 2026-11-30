---
id: spike-sorter-dense-probe-recordings
title: Spike sorter that finds more neurons with fewer errors
short: A tool that separates the spikes of individual neurons in dense electrode recordings, with fewer missed and mixed-up spikes than current sorters.
field: neuroscience
tags:
- spike sorting
- electrophysiology
- high-density probe
- neural recording
- ground truth
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Labs could sort a full recording session of hundreds of neurons overnight, and trust which units are single cells.
target:
- metric: Spike detection and assignment F1 score over all units, against ground-truth spike times in simulated recordings
  goal: ≥ 0.90
- metric: Fraction of units that are single neurons, on blind recordings with paired intracellular ground truth
  goal: ≥ 90% of units
- metric: Wall time to sort 1 hour of recording from a 384-channel probe, one H100 GPU
  goal: ≤ 20 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few GPU-weeks of development and benchmarking. One sort takes minutes to an hour on one GPU.
starting_points:
- name: SpikeInterface
  url: https://github.com/SpikeInterface/spikeinterface
  note: A framework that runs several sorters on the same data, and the easiest place to compare.
- name: Kilosort
  url: https://github.com/MouseLand/Kilosort
  note: A widely used template-matching sorter, and the main baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Modern probes record from hundreds of electrodes at once, and each electrode picks up spikes from several nearby neurons. Spike sorting separates these spikes and groups them by the neuron that produced them. Errors are common: spikes are missed, two neurons are merged into one unit, and drift in the tissue changes the waveforms over time.

These errors flow straight into any decoding analysis, because a unit that mixes two neurons carries a wrong signal.

The problem is to build a sorter that is accurate on dense recordings, flags the units it is unsure about, and copes with probe drift. A useful result is a validated sorter that removes the need for hand checks on most units.

## Why it matters

Systems neuroscience labs record from dense probes in animals, and their decoding studies depend on the units they sort. A lab running a session would use the sorter on day one to get single-neuron units overnight, and send only the flagged units to a person for review.

## The benchmark

Status: **needed**.

The reference is recordings with ground-truth spike times, from paired intracellular recordings or from simulated probes with known spike trains produced by open simulators. The held-out part is recordings and simulated sessions not used for tuning, with drift and noise settings the developer does not see until the code is frozen. The harness reports F1 against ground truth, unit purity, the flagged fraction and wall time on one H100.

## What exists today

Kilosort and related template-matching sorters are widely used, and SpikeInterface runs several of them on the same data. Recent versions are accurate on many datasets. Errors remain on drifting and low-amplitude units, and different sorters give different results on the same recording. No open sorter is known to meet a strict purity target on all recordings.

## Where to start

Start with simulated probes that have known spike trains, and reproduce a template-matching sorter's output on them. Then test on public paired recordings. Work on drift correction early, since drift often causes the largest errors. Add a per-unit confidence score, and calibrate it on ground truth so that the flagged units really are the bad ones. Compare the flagged fraction with the target before tuning anything else.

## What counts

Meets the target if the F1 and purity lines pass on hidden recordings, the flagged fraction stays low, the speed line is met, and the licence line passes. Partial results earn credit for good sorting on simulated probes alone, or for a calibrated confidence score on its own.
