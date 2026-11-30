---
id: transition-states-large-flexible-molecules
title: Transition-state searches for large flexible molecules
short: A search method for barriers in molecules of a few hundred atoms, where many floppy parts can hide the right transition state.
field: chemistry
tags:
- transition states
- large molecules
- flexible molecules
- saddle points
- scaling
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Barriers for reactions in drug-sized molecules could be computed directly, not only for model fragments that leave out the surrounding structure.
target:
- metric: Fraction of held-out reactions of molecules with 100 to 250 atoms for which the search finds a transition state with the correct connectivity, checked by path tracing
  goal: ≥ 80%
- metric: Barrier error versus a reference on the same molecules from a high-level or converged method, held-out reactions
  goal: ≤ 3 kcal/mol
- metric: Wall time per barrier for a 200-atom molecule with a semi-empirical or learned screen followed by a density functional refinement, one 32-core CPU node
  goal: ≤ 72 h
compute: A few CPU-months to build the search and reference sets. Each large molecule barrier takes days on a multi-core node.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code that can handle hundreds of atoms cheaply for the early search steps.
- name: Sella
  url: https://github.com/zadorlab/sella
  note: Open code for saddle-point searches that can be adapted for large flexible systems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most barrier calculations are done on model fragments of a few dozen atoms, because the full molecule is too costly and the search is hard. Drug-sized molecules have many floppy parts, and their surroundings can change the barrier. A fragment can give the wrong answer when the important contacts lie outside it.

The problem is to build a transition-state search that works on molecules of 100 to 250 atoms directly, finding the saddle point with the correct connectivity and a barrier within 3 kcal/mol of a converged reference. The search must cope with many nearby minima and must avoid spending its budget on the floppy parts that do not matter.

A search at this size would show whether the surroundings of a reaction change its barrier.

## Why it matters

Medicinal chemists studying covalent inhibitors need to know how the rest of the molecule affects the reactive site. On day one, a team could compare the barrier of a covalent warhead in the full molecule with the barrier in a truncated model and see whether the model is adequate.

## The benchmark

Status: **needed**.

References come from converged calculations on the same molecules for a set of reactions, generated before the search is frozen. A held-out set of reactions in molecules of 100 to 250 atoms is chosen once by the benchmark keepers. The harness checks each transition state by path tracing, reports barrier errors, and times one barrier on one 32-core CPU node.

## What exists today

Transition-state searches are routine for small molecules and fragments. For large molecules, most published studies use truncated models or semi-empirical energies, and the errors of the truncation are rarely measured. Searches on full structures are slow, and the number of local minima grows quickly with size.

## Where to start

Start with a set of 100-atom molecules where a truncated model and a converged reference are both available. Build a search that uses the semi-empirical method for the early steps, then refines the saddle point with a density functional on the reactive region. Measure the truncation error and the barrier error on held-out molecules, and check the connectivity with path tracing.

## What counts

A submission meets the target if at least 80% of held-out transition states have the correct connectivity, barrier errors are within 3 kcal/mol, and a 200-atom barrier takes 72 hours or less on one 32-core node. Partial credit goes to a search that finds correct saddle points for 100-atom molecules and to a measured truncation error on a set of reactions.
