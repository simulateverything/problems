---
id: automatic-basin-mesh-generator
title: Automatic meshing of sedimentary basins for ground motion
short: A tool that turns a 3D map of rock speeds into a mesh fine enough for accurate shaking predictions, without hand tuning.
field: earth
tags:
- mesh-generation
- ground-motion
- basin
- seismology
- hpc
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: A city could model shaking in a new basin model the same day the geology is updated, rather than waiting weeks for an expert to build a mesh by hand.
target:
- metric: Seismogram misfit against a hand-tuned reference mesh of the same basin model, up to 1 Hz, with the same solver
  goal: ≤ 3 %
- metric: Element count relative to the hand-tuned reference mesh, same accuracy target
  goal: ≤ 1.2 ×
- metric: Wall time to build the mesh for a 100 km × 100 km × 40 km basin at 1 Hz, one 64-core CPU node
  goal: ≤ 30 min
compute: Building a basin mesh runs on one CPU node in under an hour. Checking it needs a solver run on the reference mesh and the new mesh for each test model.
starting_points:
- name: SPECFEM3D
  url: https://github.com/SPECFEM/specfem3d
  note: Provides the solver and existing mesh tools that a new mesher would feed.
- name: SeisSol
  url: https://github.com/SeisSol/SeisSol
  note: Accepts unstructured meshes with topography, so it is a second check on mesh quality.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulating shaking in a sedimentary basin means building a mesh, a grid of small blocks that fits the geology. The blocks must be small where waves slow down, such as in soft sediments, and can be large in stiff rock. If the mesh is too coarse, the predicted shaking is wrong. If it is too fine, the simulation becomes too expensive to run.

Today the choice of mesh is often made by hand by an experienced user, and the result depends on that user's judgement. Each new basin model may need days of work. Automatic meshers exist for simple cases, but they often waste elements or miss thin layers and steep slopes.

The task is to write a mesher that reads a 3D seismic velocity model and topography, chooses element sizes from the local wave speed and the highest frequency of interest, and outputs a mesh that a standard solver can run. The mesh should match a carefully hand-tuned mesh in accuracy while using only a little more elements.

## Why it matters

City and regional hazard teams, and engineers designing structures in basins, use shaking simulations to estimate ground motion for a design earthquake. On day one, a team could build meshes for several candidate basin models overnight and compare the predicted shaking across them.

## The benchmark

Status: **needed**.

The reference is a set of basin models for which expert users have built hand-tuned meshes and run the solver to convergence. Test models are drawn from a withheld set of velocity models that the benchmark keepers generate after the mesher is frozen, so the tool cannot be tuned to them. The harness runs the same solver on both meshes, compares seismograms at surface receivers, and reports element counts and wall time on one 64-core CPU node.

## What exists today

Several spectral-element and discontinuous Galerkin codes can run on unstructured meshes. Mesh generation is usually done with separate tools and manual steps, and the link between the velocity model and element size is often coarse. Automated meshing for basins with topography and sharp layers has been done for specific cases, but a general, validated tool for arbitrary 3D models is not an established standard.

## Where to start

Begin with one simple basin model that has a known hand-tuned mesh, and write a sizing rule that sets element edges from the local shear-wave speed at the target frequency. Add topography next, then sharp layers and steep faults. Measure how many elements the rule wastes and tune it on the training models, not on the withheld set. Check the mesh quality with a short solver run before doing long simulations.

## What counts

The accuracy and element-count lines together earn full credit. Partial credit goes to a mesher that meets the accuracy line on flat, layered basins, or one that builds meshes for arbitrary models within the time line but with a looser accuracy target.
