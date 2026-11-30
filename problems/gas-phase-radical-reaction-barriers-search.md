---
id: gas-phase-radical-reaction-barriers-search
title: Barrier search for gas-phase radical reactions
short: A search method that finds transition states for reactions between small radicals and molecules, where the electron spin must be handled with care.
field: chemistry
tags:
- radicals
- transition states
- gas phase
- spin
- reaction barriers
difficulty: 47
benchmark: needed
status: open
reviewed: false
unlocks: Barriers for radical reactions in flames and in the atmosphere could be found automatically for new species, instead of being estimated from analogy.
target:
- metric: Mean absolute error in barrier heights of held-out radical plus molecule reactions versus CCSD(T) at the complete basis set limit, for C, H, N, O species with up to 8 heavy atoms
  goal: ≤ 1.5 kcal/mol
- metric: Fraction of held-out radical reactions for which the search finds the transition state with the correct connectivity
  goal: ≥ 85%
- metric: Quantum calculations per reaction, held-out set, one 32-core CPU node with a density functional refinement
  goal: ≤ 400 calls
compute: A few CPU-months to build the search and the reference set. Coupled cluster references for radical reactions are the main cost.
starting_points:
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open quantum code with unrestricted methods for radical reactions and reference checks.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with transition state tools for driving the search.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Reactions between small radicals and molecules set the pace of flames, of the atmosphere and of many synthetic processes. The transition states are often loose and hard to find, and the unpaired electron can make the energies sensitive to the method used. Barriers are often estimated from analogy, which can be wrong by several kcal/mol.

The problem is to build a search that finds transition states for radical plus molecule reactions in the gas phase, with barriers within about 1.5 kcal/mol of coupled cluster references on held-out reactions. The search must handle spin correctly and must find loose transition states that a standard search tends to miss.

A reliable search would let combustion and atmospheric modellers replace analogy with calculated barriers for new species.

## Why it matters

Combustion and atmospheric modellers need barriers for many radical reactions to build their mechanisms. On day one, a modeller could calculate the barriers for a set of reactions of a new fuel component and check which ones matter for the predicted ignition behaviour.

## The benchmark

Status: **needed**.

Reference barriers come from coupled cluster calculations extrapolated to the complete basis set for radical reactions, generated before the search is frozen. A held-out set of reactions is chosen once by the benchmark keepers and not used in tuning. The harness reports barrier errors, the fraction of correct transition states, and the number of calculations on one 32-core CPU node.

## What exists today

Transition-state searches for small radical reactions are standard in gas-phase kinetics studies, but each study usually builds its own search by hand. Density functional barriers for radicals can have errors of several kcal/mol, and coupled cluster references are costly. Automated treatments across reaction families are less common.

## Where to start

Start with a small set of hydrogen-abstraction reactions with published coupled cluster barriers. Build a search that generates guesses from the reactant pair and refines them with a density functional, and measure the barrier error against the reference. Extend to addition and to other reaction families, and check the spin state at each stage.

## What counts

A submission meets the target if held-out barrier errors are at or below 1.5 kcal/mol, at least 85% of transition states have the correct connectivity, and each reaction uses at most 400 calls on one 32-core node. Partial credit goes to a search that works for hydrogen abstraction and to a validated barrier comparison on a held-out set.
