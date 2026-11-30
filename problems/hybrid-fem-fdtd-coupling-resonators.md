---
id: hybrid-fem-fdtd-coupling-resonators
title: Hybrid FEM and FDTD solver for coupled nanoresonators
short: A solver that joins a detailed mesh around a small resonator to a fast grid around the rest, so both parts stay accurate.
field: photonics
tags:
- hybrid-solver
- fem
- fdtd
- resonators
- domain-decomposition
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Designers could model a resonator with fine detail inside a large photonic layout, without meshing the whole layout finely.
target:
- metric: Resonance frequency and quality factor of a silicon ring-coupled resonator vs a full FEM reference, relative error
  goal: ≤ 1 % frequency, ≤ 10 % Q
- metric: Transmission spectrum through the coupled system vs a fine FDTD reference, worst absolute error
  goal: ≤ 1 %
- metric: Wall time for a chip-scale layout, one 32-core CPU node
  goal: ≤ 4 h
compute: A 32-core CPU node with enough memory for the fine FEM reference, plus fine FDTD runs for checking. Development may need several weeks of tuning.
starting_points:
- name: MFEM
  url: https://github.com/mfem/mfem
  note: Finite element library for the detailed resonator region.
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: FDTD code that can supply the fast-grid region and the fine reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Integrated photonic chips use small resonators as filters and sensors. A ring resonator a few micrometres across can hold light for a long time, and its exact shape sets its colour and its loss. A realistic model needs fine detail near the resonator, and the waveguides around it can be modelled on a coarser grid.

Finite element methods handle fine, curved geometry well, but meshing a whole chip finely is slow. FDTD is fast on regular grids but struggles with curved detail. Joining the two at an interface is the usual route, and it is easy to get wrong.

The interface can reflect light spuriously, and that error grows with time. High-quality resonators store light for many cycles, so small interface errors can change the quality factor a lot.

The task is a hybrid solver that joins the two methods cleanly. It must keep the resonance and quality factor correct on layouts it was not tuned on, and it must run a chip-scale case on one CPU node.

## Why it matters

Integrated photonics teams would use this on day one to check resonator-based filters and sensors, with detailed resonator geometry and a realistic waveguide layout in one simulation, rather than two separate studies.

## The benchmark

Status: **needed**.

Reference data come from full FEM and fine FDTD runs of 12 coupled-resonator layouts. The benchmark keeper generates these after the code is frozen, varying the gap and ring radius, and keeps the layouts held out from the author. The harness compares resonance, quality factor and transmission, and times the chip-scale case on the stated node.

## What exists today

Hybrid and domain-decomposition methods exist for antennas and some optical problems, and coupling FDTD to FEM is an active research area. Most codes leave the interface set-up to the user. Quality factors in the high range are hard for hybrid couplings, and few open codes report them with an error estimate. Full FEM and fine FDTD are accurate but slow for chip-scale layouts.

## Where to start

Start with a single ring in a straight waveguide. Solve it fully in FEM and again with a hybrid split. Check the interface reflection first, then the resonance. Add a waveguide stub in the FDTD region, and move the interface to a cut that the fast grid resolves well. Test on the held-out layouts, and report the quality-factor error separately, since it is the most sensitive line.

## What counts

Meets the target when all three lines pass on the held-out layouts. Partial credit for a correct single-resonator hybrid that meets the frequency line, even if the quality factor or runtime misses.
