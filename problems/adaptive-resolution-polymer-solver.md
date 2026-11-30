---
id: adaptive-resolution-polymer-solver
title: Adaptive-resolution polymer solver that switches between atoms and beads
short: A simulation method that keeps atomic detail in one region of a polymer system and uses cheap beads everywhere else, with the two regions in step.
field: soft-matter
tags:
- adaptive resolution
- hybrid
- polymer solution
- multiscale
- molecular dynamics
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: A researcher could watch a polymer in a solvent at atomic detail, while the rest of the box runs cheaply, with no artificial boundary.
target:
- metric: Density and chain structure in the high-resolution region, against a full atomistic run of the same box
  goal: ≤ 2 % density difference
- metric: Flux of particles across the resolution interface, against the atomistic reference over 10⁵ steps
  goal: No net drift beyond statistical noise
- metric: Wall time for a box of 10⁶ atoms-equivalent, one H100 GPU
  goal: ≤ 4 h for 10⁶ steps
- metric: Licence
  goal: OSI-approved, builds from source
compute: Full validation needs days on one GPU for each reference box. Developers need a few small test boxes to check the interface first.
starting_points:
- name: GROMACS
  url: https://www.gromacs.org
  note: Standard atomistic engine for the high-resolution reference runs.
- name: ESPResSo
  url: https://github.com/espressomd/espresso
  note: Has long-standing adaptive-resolution and coarse-grained tools for soft matter.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An adaptive-resolution simulation has two regions in one box. One region has every atom. The other has coarse beads. The two regions exchange particles and keep the same density, so a user can zoom in on the part that matters. This saves most of the cost of an all-atom run.

The hard part is the boundary. Particles that move between regions must change their description without a jump in energy or density. A small error at the interface can make a fake flow that spreads into the whole box.

The task is a solver that handles the two resolutions in one run and keeps the interface free of artefacts. It must hold density and chain structure in the detailed region, and it must not drift in its particle flux.

## Why it matters

Polymer scientists use these hybrid runs to study solute or chain behaviour near an interface, such as a solvent around a coated particle. On day one, they could run a realistic region and a large surrounding bath in one job.

## The benchmark

Status: **needed**.

The reference is a full atomistic run of the same box, generated with a public force field in GROMACS. The held-out part is a set of box shapes and interface positions the developers do not see during tuning. The harness compares density and chain structure in the detailed region, checks particle flux across the interface, and measures wall time on one H100 GPU.

## What exists today

Adaptive-resolution schemes exist for liquids and some polymer solutions, and several are implemented in open soft-matter codes. They usually work for small molecules. Polymers with long chains that cross the interface are harder, and the flux checks are often not reported. A general, validated solver for chains is not yet standard.

## Where to start

Begin with a box of pure solvent and a simple interface between atomistic and bead regions. Check that density and flux stay flat over long runs before adding a polymer. Then add one short chain that crosses the interface and compare its structure with the full atomistic run. Tune the blending width at the interface to remove drift. Finally, test longer chains and larger boxes.

## What counts

A solver meets the target if it passes the density, flux and wall-time lines together. Partial credit goes to a solver that passes the density and flux checks for solvent alone.
