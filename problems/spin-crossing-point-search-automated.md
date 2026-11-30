---
id: spin-crossing-point-search-automated
title: Automated search for spin-crossing points between states
short: A method that finds the points where two spin states of a molecule cross in energy, which often set the rate of spin-changing reactions.
field: chemistry
tags:
- spin crossing
- minimum energy crossing point
- spin states
- reaction pathways
- transition metals
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Spin-changing reactions of metal complexes could be mapped automatically, showing when a catalyst switches to a different spin state and how fast.
target:
- metric: Energy error at the located crossing point versus multireference reference crossing points, held-out first-row transition-metal complexes
  goal: ≤ 1 kcal/mol
- metric: Fraction of held-out complexes for which the automated search finds a crossing point that the reference confirms
  goal: ≥ 80%
- metric: Quantum calculations per located crossing point, one 32-core CPU node with a standard density functional
  goal: ≤ 300 calls
compute: Several CPU-months to build the search and the reference set. Multireference references for each complex are the main cost.
starting_points:
- name: OpenMolcas
  url: https://gitlab.com/Molcas/OpenMolcas
  note: Open multireference code that can give reference crossing points for complexes.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with optimization tools that the crossing search can be built on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spin-crossing point is the geometry where two spin states of a molecule have the same energy. Spin-changing reactions often go through such a point, and its location decides whether the reaction proceeds on the lower or the higher spin surface. Finding crossing points needs the two states to be optimized together, which is hard to automate.

The problem is to build a search that locates minimum energy crossing points between spin states for first-row transition-metal complexes, with energies within about 1 kcal/mol of multireference references on held-out complexes. The search must check that the crossing is the relevant one, and it must not depend on hand-chosen starting geometries.

Such a search would let catalysis chemists check whether a spin change can happen on a given pathway.

## Why it matters

Catalysis and bioinorganic chemists need to know whether a complex can switch spin during a reaction. On day one, a team studying an iron catalyst could check where the spin switch occurs along a proposed pathway and whether it lowers the barrier.

## The benchmark

Status: **needed**.

Reference crossing points come from multireference calculations on complexes, generated before the search is frozen. A held-out set of complexes with ligand types absent from tuning is chosen once by the benchmark keepers. The harness reports crossing-point energy errors, the fraction of confirmed crossings, and the number of calculations on that set, using one 32-core node.

## What exists today

Crossing-point optimizers exist in some codes and have been used for individual complexes. Automated searches across many complexes are rarely reported. Density functional calculations are widely used, but the energies of the two states can differ by several kcal/mol from multireference values, which moves the crossing point.

## Where to start

Start with a small set of iron complexes with known crossing points. Implement a two-state optimization that minimizes the average energy with a penalty on the gap, and test the crossing energy against the reference. Add a check that the two states have the expected spins and geometries. Test on held-out complexes only after the method is fixed.

## What counts

A submission meets the target if crossing-point energies are within 1 kcal/mol of the reference on at least 80% of held-out complexes, with at most 300 calls per crossing point on one 32-core node. Partial credit goes to a search that works for iron complexes and to a confirmed crossing on a small held-out set.
