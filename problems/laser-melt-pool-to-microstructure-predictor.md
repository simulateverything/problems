---
id: laser-melt-pool-to-microstructure-predictor
title: Melt pool to microstructure predictor for laser powder bed printing
short: A model that links the heat of a laser passing over metal powder to the grain structure left behind in a 3D printed part.
field: materials
tags:
- additive-manufacturing
- melt-pool
- solidification
- microstructure
- multiscale
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Printing engineers could choose laser settings that give the grain structure they need, and predict where a part will be too weak, before the print starts.
target:
- metric: Melt pool depth and width against measured values for held-out scan settings on one alloy
  goal: Error ≤ 10 %
- metric: Grain orientation and size in the solidified track against measured electron backscatter diffraction maps
  goal: Within 15 % in mean grain size
- metric: Wall time for a 1 mm × 1 mm × 0.5 mm volume, one H100 GPU
  goal: ≤ 48 hours
compute: A GPU cluster for each parameter set. The heat flow must be resolved on a fine grid, while the grain structure is built on a coarser one, so the link between them is the costly part.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In laser powder bed fusion, a laser melts thin layers of metal powder, one track at a time. Each track forms a melt pool that cools in microseconds. The cooling rate and the direction of heat flow set the grain structure of the solid metal, which controls strength and cracking. Small changes in laser power or scan speed can change the structure of the whole part.

Simulating this needs a heat flow model on a very fine grid, a solidification model for the grains, and a way to link the two. Each model is slow on its own, and the link is hard to make accurate without a large computing budget.

The ask is a multiscale tool that takes laser and alloy settings, predicts the melt pool, and then predicts the grain structure left in the solid. It must match melt pool sizes and grain statistics for scan settings held back from the fit.

## Why it matters

Additive manufacturing engineers in aerospace and medical implants would use it on day one. They would set a scan strategy, read the predicted grain structure and the risk of weak zones, and change the settings before a costly build.

## The benchmark

Status: **needed**.

Reference data are melt pool dimensions and grain maps measured by electron backscatter diffraction on printed samples from published studies of one alloy. The benchmark keepers hold back a held-out set of scan settings, which is not released. The harness reports the melt pool error, the grain size error on the held-out set, and the wall time on one H100 GPU.

## What exists today

Heat flow models for laser melting exist in several commercial and open codes, and they give melt pool sizes for simple scans. Solidification and grain growth models exist for single tracks. Linking the two over a full part is rare, and the published links are checked on few scans. No open tool is known to me that covers both steps for many scan settings.

## Where to start

Begin with a single track of one alloy, and check the melt pool depth and width against a published measurement. Use the melt pool shape to set the local cooling rate and thermal gradient at the solid front. Feed those into a simple grain growth model, and compare the grain size with the measured maps. Fit the link to one set of scans, and hold back a second set to test.

## What counts

Meeting the target needs the melt pool error, the grain size error and the wall time together. Partial results are a melt pool model that matches measured sizes for one alloy, and a single-track grain size that matches its measured map.
