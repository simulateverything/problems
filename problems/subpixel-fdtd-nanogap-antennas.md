---
id: subpixel-fdtd-nanogap-antennas
title: Subpixel FDTD for nanoantenna feed gaps
short: A way to model tiny metal gaps in nanoantennas accurately on a coarse grid, so the field inside the gap is right.
field: photonics
tags:
- fdtd
- subpixel-smoothing
- nanoantennas
- feed-gap
- field-enhancement
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Antenna and sensor designers could size narrow gaps correctly in a fast FDTD run, without waiting for a very fine mesh.
target:
- metric: Field enhancement in a 5 nm feed gap vs a converged fine-mesh FDTD run of the same geometry, relative error
  goal: ≤ 5 %
- metric: Resonance wavelength of a gold dipole nanoantenna vs the fine-mesh run
  goal: ≤ 2 nm
- metric: Wall time for one dipole nanoantenna on a 2 nm grid, one 32-core CPU node
  goal: ≤ 20 min
compute: A 32-core CPU node. Fine-mesh reference runs need several times more memory and are the main cost.
starting_points:
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: Supports subpixel averaging, so it is a natural baseline and a source of fine-mesh references.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Optical nanoantennas use tiny gaps to concentrate light. The field in a gap of a few nanometres can be tens of times stronger than outside it, which is what makes these antennas useful for sensing. The gap is also the hardest part to simulate.

FDTD codes place the structure on a grid. A grid that is too coarse turns smooth metal edges into steps, and the field in a narrow gap then comes out wrong. A grid fine enough to resolve the gap is slow and uses a lot of memory.

Subpixel averaging is a known fix. It assigns each grid cell a mixed material value, so the coarse grid better reflects the true boundary. Its accuracy depends on the averaging rule, and it is least reliable exactly where the gap is narrowest.

The task is a subpixel FDTD method that gets the gap field right on a coarse grid. It must hold for many gap sizes and antenna shapes, not just the few cases a method was tuned on.

## Why it matters

Groups building infrared and optical nanoantennas for sensing would use this on day one to check gap sizes before lithography. A correct gap field means fewer fabrication rounds and less guesswork about which design to make.

## The benchmark

Status: **needed**.

The reference is a fine-mesh FDTD run of the same geometry, at a grid at least four times finer than the test grid. The benchmark keeper generates 30 antenna geometries after the code is frozen, varying gap size and antenna shape. The harness compares enhancement, resonance wavelength and runtime on the stated 32-core node.

## What exists today

FDTD codes, including MEEP, offer subpixel averaging, which improves accuracy on coarse grids for smooth interfaces. Accuracy falls for narrow metal gaps and strongly curved surfaces, where the averaging rule matters most. Fine-mesh runs are reliable but costly in time and memory, so designers often run only a few cases. Few open tools report a verified error estimate for gap fields.

## Where to start

Start with the subpixel averaging scheme in MEEP as a baseline. Measure gap field error on simple dipole and bowtie antennas against a fine mesh. Test alternative averaging rules at the metal-dielectric interface that sits across the gap, and keep the rule with the lowest error over all gap sizes. Then add an error estimate that refines the grid only near the gap. Report results for each gap size, so the regime where the method fails is clear.

## What counts

Meets the target if the enhancement, resonance and runtime lines pass on the hidden antenna set. Partial credit for a method that is accurate for gaps above 10 nm, or for a verified error estimate even without an accuracy gain.
