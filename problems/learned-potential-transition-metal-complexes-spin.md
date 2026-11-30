---
id: learned-potential-transition-metal-complexes-spin
title: Learned potential for transition-metal complexes with spin states
short: A learned model for metal complexes that can tell apart different spin states, which decide how these complexes behave.
field: chemistry
tags:
- transition metals
- spin states
- machine learning potential
- coordination complexes
- catalysis
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Dynamics of metal complexes could be followed with the right spin state and near-quantum energies, instead of fixing the spin by hand or running a costly calculation at each step.
target:
- metric: Mean absolute error in spin-state energy gaps versus multireference or high-level reference values, on held-out first-row transition-metal complexes
  goal: ≤ 3 kcal/mol
- metric: Mean absolute error in forces versus the same reference on held-out complex geometries
  goal: ≤ 2 kcal/mol/Å
- metric: Time for one energy and force evaluation of a 60-atom complex, one H100 GPU
  goal: ≤ 20 ms
compute: Several CPU-months to generate multireference or high-level references for complexes and a few GPU-weeks to train. Reference generation dominates the cost.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open learned potential framework that can be trained on complex geometries with spin inputs.
- name: OpenMolcas
  url: https://gitlab.com/Molcas/OpenMolcas
  note: Open multireference code for producing spin-state references on complexes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Transition-metal complexes often have several spin states within a few kcal/mol of each other, and the lowest one can change with geometry. Most learned potentials assume one spin state and cannot represent the switch between them. A calculation that gets the spin state wrong gives a wrong structure and wrong energies.

The problem is to train a learned potential on high-level data for first-row transition-metal complexes, with the spin state as an input, so that it predicts spin-state energy gaps and forces on held-out complexes. The model must handle geometries where the spin state changes, and it must be stable enough for molecular dynamics.

Such a model would let catalysis and bioinorganic groups follow metal complexes with the correct spin behaviour.

## Why it matters

Catalysis chemists designing iron or cobalt catalysts need to know how the spin state changes during a reaction. On day one, a team could run dynamics of a catalyst intermediate and see where the spin state crosses over, then check the crossing point with a targeted calculation.

## The benchmark

Status: **needed**.

Reference spin-state gaps and forces come from multireference or high-level calculations on complexes, generated before the model is frozen. A held-out set of complexes with ligand types absent from training is chosen once by the benchmark keepers. The harness reports spin-state gap errors and force errors on that set, and times one evaluation of a 60-atom complex on one H100 GPU.

## What exists today

Learned potentials for organometallic species are few, and most are trained on a narrow set of metals or ligands. Spin-state treatment is rarely built in, so the models usually describe one state. Density functional calculations are widely used for complexes, but their spin-state gaps have errors of several kcal/mol.

## Where to start

Begin with one metal and a small ligand set. Compute spin-state gaps with a multireference method for a sample of geometries, and train a model with the spin as an input. Test the gap errors on held-out geometries, then add a second metal. Check the spin-crossover region in a short dynamics run before the held-out test.

## What counts

A submission meets the target if held-out spin-state gap errors are at or below 3 kcal/mol, force errors at or below 2 kcal/mol/Å, and a 60-atom evaluation takes 20 ms or less on one H100. Partial credit goes to a model that handles one metal row well and to a validated spin-crossover region in a dynamics run.
