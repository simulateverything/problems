---
id: automated-wannier-dmft-input-pipeline
title: An automated Wannier-orbital pipeline for DMFT input
short: A tool that turns a crystal structure into the correlated orbital model that a DMFT calculation needs, without hand choices.
field: quantum-matter
tags:
- wannier-functions
- dmft-input
- downfolding
- automation
- materials-workflow
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: DMFT studies could be run across many materials, not only the few where a specialist built the orbital model by hand.
target:
- metric: Band energies near the Fermi level, against the full density functional calculation, mean error over 20 test materials
  goal: ≤ 20 meV
- metric: Fraction of the 20 materials where the pipeline runs with no manual input
  goal: ≥ 90%
- metric: Wall time per material for the orbital model, one 16-core CPU node
  goal: ≤ 1 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-hours per material for the density functional step, plus minutes for the orbital construction.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open density functional code that produces the band structure the orbital model is built from.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A DMFT calculation needs a small model of the correlated electrons, usually a set of localised orbitals on a few atoms. Building that model is called downfolding. It means choosing which bands and orbitals to keep and how to represent them. Today this is often done by hand, and the choices shape the result.

Wrong choices can give a model that looks right but misses the physics, and it is hard to see that from the output alone. Hand-built models also make it slow to study many materials.

The task is to write a pipeline that takes a crystal structure, builds maximally localised orbitals from the density functional bands, selects the correlated subspace by a fixed rule, and writes a model in the format a DMFT code reads.

## Why it matters

Researchers running DMFT on many materials would use it on day one to build their input models quickly and in a consistent way, so that results can be compared across compounds.

## The benchmark

Status: **needed**.

Band energies from the full density functional calculation are the reference, and they are generated fresh for each test material with the same settings. The benchmark keepers choose 20 test materials after the pipeline is frozen, with a mix of metals and insulators. Reference hardware is one 16-core CPU node. The harness reports the band error, the success rate and the time per material.

## What exists today

Wannier-function construction is available in several open codes and is widely used. Choosing the correlated subspace is still mostly manual, and many DMFT papers do not describe the rule they used. Automated pipelines exist for some workflows but are not standard across the field.

## Where to start

Pick ten simple materials and build their localised orbitals with a standard Wannier code. Write a fixed rule for choosing the correlated orbitals, such as those near the Fermi level with a given character. Compare the band energies to the full calculation, and fix the rule where it fails. Then run the rule on the 20-material test set without any changes.

## What counts

Meets the target if the band error, success rate and time lines are all met on the held-out set. Partial credit goes to a rule that reproduces the band energies on ten materials and to a pipeline that writes valid DMFT input without manual steps.
