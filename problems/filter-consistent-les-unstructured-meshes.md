---
id: filter-consistent-les-unstructured-meshes
title: A large-eddy model that stays consistent on irregular meshes
short: A way to run large-eddy simulations on irregular meshes so that the turbulence model does not depend on how the cells are shaped.
field: fluids
tags:
- large-eddy-simulation
- subgrid
- unstructured-mesh
- turbulence
- filtering
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Designers could run large-eddy simulations on the messy meshes that real parts need, trusting that cell shape alone does not change the turbulence answer.
target:
- metric: Energy spectrum of forced isotropic turbulence at a Taylor-scale Reynolds number near 100, on skewed unstructured meshes, against DNS
  goal: ≤ 5% error in inertial-range energy level
- metric: Mean velocity profile and wall shear stress in a channel at a friction Reynolds number near 180, on unstructured meshes, against DNS
  goal: ≤ 5% error
- metric: Wall time for 10^7 cells over 1 000 time steps, one 64-core CPU node
  goal: ≤ 6 h
compute: Several months of work. Test cases run on up to 10^7 cells, with each run taking hours on one 64-core CPU node.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: An open CFD code with large-eddy models and unstructured meshes, a practical testbed for a new filter definition.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A large-eddy simulation resolves the large eddies and models the small ones with a subgrid model. The subgrid model depends on a filter width, a length scale that says which eddies are too small to resolve. On a uniform grid the width is clear. On an irregular mesh, with stretched or skewed cells, it is not.

Most codes define the width from the cell volume or the cell edge lengths. Those choices do not respect the cell shape, so the same turbulence can give different subgrid energy and different spectra when the mesh is reshaped. That makes the answer depend on the mesh in a way the physics does not justify.

The task is to define a filter and width for unstructured meshes that is consistent with the filtering used in the subgrid model. The aim is that the resolved turbulence, measured by spectra and mean profiles, does not move when the cell shape changes.

## Why it matters

Automotive, turbomachinery and building engineers run LES on real geometries, which need unstructured meshes. Consistent filtering lets them trust the turbulence statistics on those meshes and avoid redoing a study when the mesh is changed.

## The benchmark

Status: **needed**.

Reference data come from published direct numerical simulations of isotropic turbulence and channel flow. A set of skewed meshes, and one friction Reynolds number, are held out. Those meshes are generated and run by the benchmark keepers after the code is frozen. The harness reports spectrum error, profile error and wall-shear error across the mesh set. Speed is measured on one 64-core CPU node.

## What exists today

Most LES solvers filter on structured or nearly uniform meshes. On irregular cells the filter width is approximate, and the answer shifts with cell shape. Open and commercial LES codes use approximate width definitions. Mesh-shape independence has been checked for only a few cell types and skewness levels.

## Where to start

Start with the standard subgrid model and the default width in OpenFOAM on the isotropic test case. Measure how the spectrum changes across the skewed mesh set. Then test a width based on the local cell geometry, chosen so that the filter's effect is the same whatever the cell shape. Verify on the channel case with the held-out mesh set.

## What counts

Meeting the spectrum and channel targets on the blind mesh set counts as full success. Partial credit goes to a width definition that cuts the mesh-to-mesh spread in spectra, or one that is consistent on the channel case alone.
