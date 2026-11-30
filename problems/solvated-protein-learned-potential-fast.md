---
id: solvated-protein-learned-potential-fast
title: A machine-learned potential for whole solvated proteins at force-field cost
short: An energy model trained on quantum chemistry that can simulate a whole protein in water with the accuracy of quantum methods and the speed of a standard force field.
field: biology
tags:
- machine learning potential
- solvated protein
- molecular dynamics
- quantum accuracy
- gpu
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Protein simulations could reflect chemistry that force fields cannot describe, such as reactions and charge transfer, at a cost that makes them routine.
target:
- metric: Energy and force error vs a reference quantum method (DFT with a well-tested functional) on 500 held-out protein configurations in water
  goal: energy MAE ≤ 1 kcal/mol per residue, force MAE ≤ 1 kcal/(mol·Å)
- metric: Stability over 100 ns of 10 held-out proteins in water, vs experimental folds
  goal: backbone RMSD ≤ 3.0 Å in ≥ 80% of runs
- metric: Simulation speed for a 25,000-atom solvated protein, one H100 GPU
  goal: ≥ 5 ns per day
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Generating the training set costs tens of thousands of CPU-core-days of quantum calculations. Training costs thousands of GPU-days.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned potential architecture used for molecular and materials systems.
- name: DeePMD-kit
  url: https://github.com/deepmodeling/deepmd-kit
  note: A toolkit for machine-learned potentials that runs in MD engines.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU simulation engine where a learned potential can be hosted.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Force fields are fast, but their energies are fixed in form and approximate. Quantum chemistry is accurate, but it is far too slow for a protein in water. Machine-learned potentials trained on quantum data sit between the two, and they can describe chemistry that force fields miss. Running one on a whole solvated protein for long times is still costly.

The difficulty is that the protein and water together make a large, varied system. The training data must cover folded and unfolded states, many surface contacts and water in many arrangements. Errors that look small per atom can add up over a long run.

The task is to build an open learned potential for a solvated protein, trained on quantum data, that keeps proteins folded over long runs and reaches a simulation speed close to that of a force field on one GPU.

## Why it matters

Chemists and biologists who study reactions, charge transfer or metal chemistry in proteins, where force fields are known to fail. They use it on day one to run a long simulation of a protein with the chemistry handled by the learned potential.

## The benchmark

Status: **needed**.

Use a quantum reference method on held-out protein configurations in water, drawn from simulations not used in training. Report energy and force errors against the reference, then run 100 ns trajectories on held-out proteins and compare the folds with experiment. Measure speed on one H100 for a 25,000-atom system.

## What exists today

Machine-learned potentials for small molecules and materials are accurate and in use. For whole proteins in water, published models are mostly smaller, or are restricted to parts of a system, and their speed is well below a force field. Long-run stability and transfer to new proteins are the main open questions.

## Where to start

Begin with a learned potential for a small solvated peptide and grow the training set toward a full protein. Choose the training configurations by an uncertainty measure, so that rare states are covered. Check the energy and force errors on held-out configurations, then run long simulations. Report failure modes, since they are as important as the average error.

## What counts

Meeting all targets earns full credit. Partial credit goes to a potential that meets the energy and force target on held-out configurations, even if the speed target is missed.
