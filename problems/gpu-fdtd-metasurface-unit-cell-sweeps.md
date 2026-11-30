---
id: gpu-fdtd-metasurface-unit-cell-sweeps
title: GPU FDTD for dispersive metasurface unit-cell sweeps
short: A fast, open GPU solver that tests thousands of tiny metasurface designs by stepping light's wave equations directly.
field: photonics
tags:
- fdtd
- gpu
- metasurface
- dispersive-materials
- parameter-sweep
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Designers could run a full sweep of metasurface shapes overnight on one GPU, not over weeks on a cluster.
target:
- metric: Transmitted amplitude and phase of benchmark unit cells vs MEEP on the same mesh, worst case over 50 unseen cells
  goal: ≤ 0.5 % amplitude, ≤ 1° phase
- metric: Wall time for a 1000-cell sweep, each cell resolved to 10 nm, one H100 GPU
  goal: ≤ 30 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU workstation or cloud GPU for development, plus a CPU install of MEEP for reference runs. A few weeks of focused engineering.
starting_points:
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: Mature open FDTD code with dispersive materials, and a clear reference for checking results.
- name: openEMS
  url: https://github.com/thliebig/openEMS
  note: A second open FDTD code, useful as an independent check of field values.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metasurface is a flat sheet covered with tiny shapes, each much smaller than the wavelength of light. Each shape bends, delays or absorbs light in a chosen way. A designer picks a shape and then needs to know how the whole sheet responds.

The standard tool for this is the finite-difference time-domain method, or FDTD. It steps Maxwell's equations forward in time on a 3D grid. For a given grid it is exact, but a single unit cell can take minutes to hours on a CPU. A sweep over thousands of shapes, sizes and materials can take weeks.

Materials make it harder. Metals and many dielectrics respond differently at each colour. This dispersion must be modelled with extra auxiliary fields in every update step, which costs memory and time.

The task is a GPU FDTD code for unit cells with dispersive materials. It must match a trusted open code to a tight tolerance, and it must run large sweeps quickly on one GPU. A fast answer that is wrong does not count.

## Why it matters

Metasurface designers in optics, sensing and displays would use this on day one to screen candidate shapes before they make a mask. A fast, checked sweep lets them pick a handful of designs to fabricate, saving days of cluster time and fewer weak designs reach the clean room.

## The benchmark

Status: **needed**.

Reference data comes from MEEP, run on the same mesh with the same material models, for 50 unit cells that the author never sees. A benchmark keeper generates these cells after the code is frozen, so they cannot be tuned against. The harness compares transmitted amplitude and phase, and checks energy conservation on lossless cells. Speed is timed on one H100 GPU for a 1000-cell sweep at the stated mesh.

## What exists today

MEEP is the main open FDTD code for photonics. It is mature, supports Drude and Lorentz dispersive materials, and runs well on CPUs with MPI. openEMS is an open FDTD code aimed mainly at microwave and antenna problems. Both are reliable. Neither is built around large batches of small unit cells on one GPU, so large sweeps are costly in CPU time.

## Where to start

Begin with a single 2D unit cell and a Drude-Lorentz metal model, which MEEP already supports, and match MEEP output exactly. Port the field update to CUDA or a portable GPU library, then add the dispersive auxiliary fields. Check every step against MEEP before adding the next feature. Use a batch layout so many cells run at once. Profile memory traffic early, since field updates are usually memory-bound. Keep the sweep driver separate so the same solver can be called from scripts.

## What counts

Meets the target if all three lines pass on the unseen cells. Partial credit for correct solves at a lower speed, or for a correct 2D solver that matches MEEP but is not yet fast enough for the sweep line.
