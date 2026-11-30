---
id: pericyclic-reaction-barriers-automated
title: Automated barriers for pericyclic reactions
short: An automated method that finds transition states for pericyclic reactions, a class of concerted reactions where bonds move together in one step.
field: chemistry
tags:
- pericyclic reactions
- transition states
- concerted reactions
- organic chemistry
- automation
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could predict which pericyclic reactions proceed and under what conditions, without designing each transition state by hand.
target:
- metric: Mean absolute error in barrier heights for held-out pericyclic reactions (cycloadditions, electrocyclizations, sigmatropic shifts) versus CCSD(T) or high-level reference barriers
  goal: ≤ 2 kcal/mol
- metric: Fraction of held-out pericyclic reactions for which the automated search finds the correct transition state
  goal: ≥ 85%
- metric: Quantum calculations per reaction, held-out set, one 32-core CPU node with a standard density functional
  goal: ≤ 500 calls
compute: A few CPU-months to build the search and the reference set. High-level references for each reaction are the main cost.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with transition state tools that the search can be built on.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open quantum code for the density functional and coupled cluster checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Pericyclic reactions, such as the Diels-Alder reaction and electrocyclic ring closures, proceed in a single concerted step, with several bonds forming and breaking together. Their transition states are often unusual, and a standard search can miss them or find a different saddle point. Chemists design these transition states by hand with rules that work for common cases only.

The problem is to build an automated search that finds the right transition state for a broad set of pericyclic reactions, and gives barriers within about 2 kcal/mol of high-level references on held-out reactions. The search must not rely on rules fitted to the test set, and it must handle the stereochemistry that controls which product forms.

A reliable search would give chemists a barrier for a new pericyclic reaction without a manual design step.

## Why it matters

Synthetic chemists use pericyclic reactions to build rings with defined stereochemistry. On day one, a team designing a cycloaddition could compare the barriers for the candidate stereoisomers and pick the route that gives the product they want.

## The benchmark

Status: **needed**.

Reference barriers come from published high-level calculations on pericyclic reactions, generated before the search is frozen. A held-out set of reactions is chosen once by the benchmark keepers, drawn from classes not used in design. The harness reports barrier errors, the fraction of correct transition states, and the number of calculations on that set, using one 32-core CPU node.

## What exists today

Standard transition-state searches find many pericyclic transition states, but they often need manual guidance for stereochemistry or for unusual geometries. Specialized rules exist for some reaction classes. Automated treatments across classes are less common.

## Where to start

Start with one reaction class, such as Diels-Alder reactions, and collect reference barriers from published calculations. Build a search that generates the starting geometry from the reactants and the bonds that change, and test whether it finds the correct transition state. Extend to electrocyclizations and sigmatropic shifts, and check the stereochemistry of the products.

## What counts

A submission meets the target if held-out barriers are within 2 kcal/mol, at least 85% of transition states are found, and each reaction uses at most 500 calls on one 32-core node. Partial credit goes to a search that works for one class of pericyclic reaction and to a stereochemistry check on held-out cases.
