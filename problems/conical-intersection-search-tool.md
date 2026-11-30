---
id: conical-intersection-search-tool
title: Automatic search for conical intersections in excited molecules
short: Finds the points where two excited states of a molecule meet, which steer light-driven reactions, without a chemist choosing the geometry by hand.
field: chemistry
tags:
- conical-intersection
- excited-states
- geometry-search
- photochemistry
- automation
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Photochemists could map the routes a light-driven reaction can take in a few hours, instead of weeks of manual searching.
target:
- metric: Energy of the located intersection vs published intersection energies for held-out molecules, mean absolute difference
  goal: ≤ 0.05 eV
- metric: Fraction of held-out molecules where the search finds at least one intersection in the expected region
  goal: ≥ 90%
- metric: Wall time for a full search on a 30-atom molecule, one 32-core CPU node
  goal: ≤ 2 hours
compute: Each search needs many excited-state gradient and coupling evaluations. A search on a medium-sized molecule runs on a CPU node within a working day.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open-source code with excited-state gradients that a search tool could be built on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Two electronic states of a molecule can come very close at a special geometry, called a conical intersection. At that point a molecule that absorbs light can switch to the ground state without emitting light. Conical intersections therefore decide which products a light-driven reaction gives and how fast they form.

Finding them is hard. The surfaces are steep, the states change character along the way, and the search often needs a good start. Chemists usually search by hand, guided by intuition and trial.

The task is to write a tool that locates conical intersections automatically for organic molecules, and to show that it finds the intersections reported in the literature.

## Why it matters

Computational photochemists and the teams that design light-responsive molecules would use it on day one. It gives a list of candidate funnels to study further with dynamics, and it lets a group compare molecules by the geometry of their funnels.

## The benchmark

Status: **needed**.

Reference data are conical intersection geometries and energies from published studies of organic molecules. Some molecules are held out and kept blind by the benchmark keepers, including several not in the literature that are checked later by a higher-accuracy method. The harness reports energy agreement and detection rate on the stated CPU node.

## What exists today

Some open and commercial excited-state packages include intersection search modes. They work for many small molecules, but they often need a good starting geometry and expert settings. Results for larger molecules are less consistent, and there is no common benchmark set for comparing searches.

## Where to start

Begin with a small molecule where the conical intersection is well documented, such as ethylene or a related small alkene. Implement a penalty-constrained search with gradients from an existing excited-state code. Test how often it finds the intersection from random starting geometries. Then move to larger chromophores. Save every search, including failed ones, so that the detection rate can be checked.

## What counts

Meets the target if the energy and detection lines both hold on held-out molecules on the stated node. Partial credit goes to a search that finds the right intersection for a stated subset of molecule classes, reported honestly.
