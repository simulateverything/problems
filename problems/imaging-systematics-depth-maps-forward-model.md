---
id: imaging-systematics-depth-maps-forward-model
title: Imaging systematics forward model for galaxy survey mocks
short: A way to imprint the effects of uneven survey depth and star contamination on simulated galaxy maps, so that analysis pipelines can be tested against them.
field: cosmology
tags:
- systematics
- imaging
- depth-maps
- forward-model
- galaxy-surveys
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Survey teams could measure how much their clustering results depend on imaging systematics, using mocks with realistic depth and contamination patterns.
target:
- metric: Galaxy density variation with survey depth, max relative difference from the observed density trend in the survey, over 10 depth bins, one 64-core CPU node
  goal: ≤ 3%
- metric: Recovery of the clustering after systematics are removed, max relative bias in the correlation function on scales of 1 to 100 degrees, against the unsystematic input mock
  goal: ≤ 2%
- metric: Wall time to apply the systematics model to a mock map at nside = 4096, one 64-core CPU node
  goal: ≤ 10 s
compute: CPU work with public depth maps and mock maps. A few months of work for a strong engineer.
starting_points:
- name: healpy
  url: https://github.com/healpy/healpy
  note: Handles HEALPix maps for the depth and density templates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Galaxy catalogs are shaped by the telescope as well as by the sky. Stars in the Milky Way, dust, and changes in the depth of the observations all alter how many galaxies are detected in a given patch. These imaging systematics can add clustering on large angular scales that looks like cosmological signal.

Analysis pipelines remove these effects with templates, such as depth maps and star counts, that are fitted to the galaxy density. Testing such a pipeline needs mocks in which the systematics are present in a realistic way, and in which the true answer is known.

The problem asks for a forward model that imprints depth and contamination patterns on a mock galaxy map, reproduces the observed density trend with depth, and allows a pipeline to recover the unsystematic clustering.

## Why it matters

Survey teams testing their clustering pipelines would use it on day one. They can then check that their template-correction step recovers the true clustering, and find out which scales are affected.

## The benchmark

Status: **needed**.

Reference density trends come from the observed depth dependence in a public survey release, over 10 depth bins fixed before freezing. A held-out set of depth and contamination maps is chosen by the benchmark keepers after freezing. The harness compares the density trend with depth, and checks the recovered clustering against the unsystematic mock. Timing is measured on one 64-core CPU node at nside = 4096.

## What exists today

Survey collaborations use depth and star-count templates in their pipelines, and mocks with imprinted systematics appear in their validation work. The imprint is usually tied to one survey and is not released in general form. Simple templates are standard, and their performance on large scales is checked, but the checks against a range of systematics maps are limited. A general, validated forward model is not yet standard.

## Where to start

Start with one public depth map and the observed galaxy density as a function of depth. Build a mock with a density that depends on depth in the same way, and check the trend. Add a star-count template and a dust-like pattern. Run the standard template correction on the mock and measure the recovered clustering on scales of 1 to 100 degrees.

## What counts

Meets the target if all three lines pass on the held-out maps. Partial credit for the depth trend reproduced for one survey, or for the recovery check passed on the largest scales only.
