---
id: micrograph-to-three-dimensional-grain-reconstruction
title: Three-dimensional grain structure from serial micrograph slices
short: A tool that builds a three-dimensional model of a metal's grains from a stack of flat microscope images taken layer by layer.
field: materials
tags:
- microstructure
- ebsd
- reconstruction
- grains
- image-analysis
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Materials scientists could take a stack of slice images and get a full 3D grain model in an hour, so that grain shapes can feed directly into simulations.
target:
- metric: Grain count and mean grain volume against measured 3D values from a published serial sectioning dataset
  goal: Error ≤ 5 %
- metric: Grain boundary surface area per volume against the same measured dataset
  goal: Error ≤ 10 %
- metric: Wall time for a stack of 200 slices, one 16-core CPU node
  goal: ≤ 1 hour
compute: A workstation is enough. The work is image registration, grain segmentation and surface meshing for each stack.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metal's behaviour depends on the shape and size of its grains in three dimensions. A flat cut through the metal shows only a slice of each grain, so grain size from a single image can be misleading. Serial sectioning solves this: the surface is polished away layer by layer, and an image is taken at each layer. The stack of images then describes the grains in full.

The hard parts are aligning the slices, deciding which pixels belong to the same grain across layers, and handling the grains that are cut by the edge of the image. Each step can introduce errors that change the grain count and the boundary area.

The ask is a tool that reads a stack of slice images, reconstructs the grains in three dimensions, and reports grain size and boundary area with the uncertainty of each step.

## Why it matters

Metallurgists who study grain growth and mechanical behaviour would use it on day one. They would load a stack of images from their microscope, and use the grain shapes in a simulation or in a study of how the grains deform.

## The benchmark

Status: **needed**.

Reference data are measured three-dimensional grain statistics from a published serial sectioning dataset, which the benchmark keepers use as ground truth. A held-out stack of slices from a second published sample is kept back and not released. The harness reports the grain count, volume and boundary area errors on that held-out sample, and the time on one 16-core CPU node.

## What exists today

Commercial and open microscopy packages can align slices and segment grains, and several research groups have published pipelines for serial sectioning. Most are built for one sample type and need manual steps for each stack. No open general tool is known to me that gives the grain statistics and their uncertainty automatically for several metals.

## Where to start

Start with a short stack of synthetic slices from a known grain model, so that the answer is known. Register the slices with a rigid alignment, then segment the grains by matching regions in neighbouring slices. Check the grain count against the known model. Then apply the pipeline to one published stack, and report the errors. Keep each step as a separate function, so that its error can be measured on its own.

## What counts

Meeting the target needs the grain count, the boundary area and the run time together. Partial results are a pipeline that recovers the grain count of a synthetic stack, and a match to the measured statistics for one published sample.
