---
id: automatic-neuron-segmentation-electron-microscopy
title: Automatic neuron tracing in electron microscopy volumes
short: Software that traces every neuron and synapse in a large electron microscope image of brain tissue, accurately enough that most manual checking can be skipped.
field: neuroscience
tags:
- connectomics
- segmentation
- electron microscopy
- image analysis
- neurons
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: A wiring diagram of a piece of brain could be produced in weeks, with people checking only the places where the software is unsure.
target:
- metric: Merge errors per mm of axon, on the blind subvolumes, against a human-proofread ground truth segmentation
  goal: ≤ 0.5 per mm
- metric: Split errors per mm of axon, on the same blind subvolumes, against the same ground truth
  goal: ≤ 1 per mm
- metric: Synapse detection F1 score, against the blind ground-truth synapse list
  goal: ≥ 0.90
- metric: Fraction of the volume flagged for human review, on the blind subvolumes
  goal: ≤ 5%
- metric: Wall time to segment a 1 mm³ volume at reference resolution, one 8-GPU H100 node
  goal: ≤ 7 days
compute: Training takes weeks on a multi-GPU node. A full volume run takes days on one node. Public image volumes keep the data cost low.
starting_points:
- name: Neuroglancer
  url: https://github.com/google/neuroglancer
  note: A browser viewer for very large image volumes and segmentations, useful for checking results.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Connectomics maps every neuron and connection in a piece of brain, using images from an electron microscope. Tissue is cut into thousands of thin slices, and the images are stacked into one volume. The hard step is segmentation: deciding which voxel belongs to which cell. Axons can be only tens of nanometres wide, and they run for long distances through dense tissue.

Current pipelines combine neural networks for detecting cell boundaries with agglomeration, which merges pieces into cells, and with human proofreading. Proofreading costs far more than the computer part, and it is the main reason these projects take years.

The problem is to segment a volume and detect its synapses with few enough errors that people only need to check the flagged parts. The tool should report its own uncertainty so that the flags are reliable.

## Why it matters

Connectomics labs and groups building cell-type atlases need the wiring of real tissue. A lab working on one brain region would run the tool on day one to turn a new imaging run into a candidate wiring map, then send the flagged parts to proofreaders.

## The benchmark

Status: **needed**.

The reference is a public electron microscopy volume with a dense, human-proofread segmentation and synapse list, such as the public MICrONS mouse cortex data. The held-out part is subvolumes not used for training, with the ground truth kept by the benchmark keepers. The harness counts merge and split errors per mm of axon, computes synapse F1 and the flagged fraction, and reports runtime on one 8-GPU H100 node.

## What exists today

Published pipelines combine convolutional networks for boundary detection with agglomeration and human proofreading, and they have produced complete wiring diagrams of small volumes. Accuracy on thin axons and on very large volumes is the bottleneck, and proofreading still dominates the cost. Open tools exist, but reaching a low flagged fraction at full scale is not a solved problem.

## Where to start

Start with a small public subvolume and a published boundary-detection network. Measure merge errors on thin axons, and find which errors cause most of the proofreading work. Try uncertainty estimates to flag regions for review, and check that the flags catch the errors. Add a second pass that re-checks segment boundaries across slices. To scale up, split the volume into overlapping blocks, stitch them, and check the seams on the benchmark.

## What counts

Meets the target if the merge, split and synapse lines pass on the blind subvolumes, and the flagged fraction is at or below target. Partial results earn credit for a correct segmentation of one subvolume, or for a synapse detector that meets its line alone.
