---
id: transferable-learned-correction-for-protein-force-fields
title: A learned correction that makes a protein force field transferable
short: A machine-learned energy term that adds the missing physics to a standard protein force field, so it works across protein types it was not built for.
field: biology
tags:
- force field
- machine learning
- transferability
- correction
- protein energy
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: A single protein force field could be trusted across enzymes, membranes and disordered regions, without a separate tuning effort for each class.
target:
- metric: Energy error vs quantum chemistry on fragments cut from held-out proteins, same chemistry, 500 fragments
  goal: MAE ≤ 0.5 kcal/mol
- metric: Folded-state stability of 20 held-out proteins from classes absent from training, 1 µs simulations, vs experimental structures
  goal: backbone RMSD ≤ 2.5 Å in ≥ 75% of runs
- metric: Wall time per 1 µs of a 150-residue protein in water, one H100 GPU
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Generating quantum training data costs thousands of CPU-core-days. Training the correction needs a few hundred GPU-days. Validation costs a few thousand GPU-hours.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A simulation engine that can host a learned energy term as a custom force.
- name: TorchANI
  url: https://github.com/aiqm/torchani
  note: An example of a learned potential with a GPU implementation for organic chemistry.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard protein force fields are fast and mostly good, but each one has blind spots. A common failure is a fragment that is unusual, or a protein class that was not in the tuning set, where the energies drift away from quantum results. Adding a learned correction can fix those gaps, provided it does not spoil the parts that already work.

The hard part is transfer. A correction fitted to fragments can overfit to them, and a correction that is checked only on the training classes says nothing about new ones. Its cost must also stay close to that of the base field, or nobody will run it.

The task is to build an open learned correction for a protein force field, and to show that it is accurate on fragments from held-out protein classes and keeps held-out proteins folded.

## Why it matters

Teams that simulate many different proteins and need one energy model they can apply without retuning. They use it on day one to set up a new protein family, knowing the energy model has been checked on classes like it.

## The benchmark

Status: **needed**.

Use quantum reference energies on fragments cut from held-out proteins, grouped by protein class, and hold out whole classes that are absent from training. Run 1 µs simulations on held-out proteins, starting from experimental folds, and report folded-state fractions against experimental structures. Time one 150-residue protein on one H100.

## What exists today

Machine-learned corrections for force fields have been published, and some learned potentials cover proteins at a higher cost. Their transfer to new protein classes is less well measured than their accuracy on the training classes. Open corrections that are checked on held-out classes and kept at near force-field cost are not yet common.

## Where to start

Build the quantum fragment set with classes held out from the start. Fit a correction that depends only on local chemistry, so it can transfer. Add the correction to the base field as a custom term and check the folded-state stability before measuring the energies. Report the results class by class, including the classes where the correction hurts.

## What counts

Meeting all targets earns full credit. Partial credit goes to a correction that meets the fragment energy target on held-out classes, even if the simulation stability target is missed.
