---
id: cad-driven-automatic-mesher-fdtd
title: Automatic FDTD grid generator for CAD nanostructures
short: A tool that turns a CAD drawing of a nanostructure into a stable FDTD grid, so users do not hand-tune the mesh.
field: photonics
tags:
- mesh-generation
- fdtd
- cad
- nanostructures
- stability
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Students and engineers could go from a CAD drawing to a checked simulation in one step, instead of spending days on the grid.
target:
- metric: Resonance of 50 test nanostructures vs a hand-tuned reference grid, worst relative error
  goal: ≤ 0.5 %
- metric: Time to build the grid for a 1 mm × 1 mm × 1 µm layout with 20 nm features, one 8-core laptop CPU
  goal: ≤ 2 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A laptop CPU for most tests and a CPU node for the largest layouts. A few weeks of engineering.
starting_points:
- name: Gmsh
  url: https://gmsh.info
  note: Open mesher with CAD import and scripting. Its tetrahedral meshes do not suit FDTD directly, but its geometry handling is useful.
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: FDTD code whose grids the new tool would feed.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An FDTD simulation runs on a regular grid. Every shape in the design has to be turned into grid cells before the solver can start. For simple rectangles this is easy. For rounded, rotated or tilted nanostructures, the grid must be chosen with care.

Grid choice has real consequences. A grid that is too coarse blurs edges and shifts resonances. A grid with mismatched cell sizes can make the time step too large, and the run then becomes unstable. Many users learn these rules by trial and error.

Drawing tools already describe shapes precisely. What is missing in many open workflows is a step that reads a CAD file, picks a resolution, checks stability and writes a grid that a solver can run without manual tuning.

The task is a tool that does this for nanostructures. It must produce grids whose results agree with a hand-tuned reference, and build them quickly on a laptop.

## Why it matters

Photonics engineers and teaching labs would use this on day one to set up a simulation from a CAD file, without first learning the grid rules. Fewer setup errors means more of their time goes to the design question itself.

## The benchmark

Status: **needed**.

Reference resonances come from grids tuned by an experienced user. The benchmark keeper generates them for 50 nanostructures drawn after the tool is frozen, including curved and rotated shapes. The harness compares resonance, grid size and build time on the laptop CPU. Each grid is also run for 10⁵ time steps to check stability.

## What exists today

Commercial FDTD suites include grid generators that work well for common shapes. Open FDTD codes such as MEEP build grids from scripted geometry, and users often tune the resolution by hand. Automatic conversion of arbitrary CAD geometry is possible but not standard in open tools, and rounded shapes often get a staircase grid by default. Users still choose the resolution and check stability themselves.

## Where to start

Start with rectangles and circles defined in a script, and generate the grid automatically. Check the resonance against a hand-tuned grid. Add a step that reads a simple STEP or STL file, and handle rotated and tilted shapes using subpixel smoothing. Include an automatic stability check that sets the time step and warns when the grid is too coarse for the features. Keep the resolution rule in one place, so users can see and change it.

## What counts

Meets the target if the resonance, build time and licence lines pass on the 50 hidden nanostructures. Partial credit for a correct grid generator for rectangles and circles, or for a working stability check even when curved shapes are not yet handled.
