---
id: charged-ligand-finite-size-correction
title: Free energies for charged ligands that account for the box
short: A correction for the artefacts that appear when a charged drug is simulated in a finite box of water, so that its binding strength is not biased.
field: biology
tags:
- alchemical free energy
- charged ligands
- finite size
- electrostatics
- binding
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Charged drugs and fragments, which are common, could be included in free energy campaigns without the systematic errors that now make them hard to trust.
target:
- metric: Corrected vs uncorrected binding free energy, net-charged ligand pairs, vs experimental affinities on 20 held-out pairs
  goal: RMSE reduced by ≥ 30% relative to no correction
- metric: Residual error after correction vs a larger box reference, same ligand pairs, 10 held-out systems
  goal: ≤ 0.3 kcal/mol
- metric: Extra cost of the correction, one H100 GPU, per perturbation
  goal: ≤ 5 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Reference runs in large boxes, several hundred GPU-hours, plus development runs on a single GPU.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Supports the periodic electrostatics needed to test finite-size effects.
- name: perses
  url: https://github.com/choderalab/perses
  note: A relative free energy package where a charge correction could be added.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Free energy calculations often simulate a ligand inside a small box of water, with the protein and water repeated through space. When the ligand has a net charge, the repeated copies interact with each other and bias the result. The error can reach a noticeable fraction of a kcal/mol, which is large for a potency decision.

Corrections for this effect exist, but they are approximations and their accuracy depends on the box size and the water model. A correction that works on one system may not work on another with a different charge.

The task is to build an open correction that removes the finite-size bias for charged ligands, and to show that it moves results toward a larger-box reference on held-out systems.

## Why it matters

Drug design teams working on charged molecules, which include many approved drugs and most basic amines. They use it on day one to correct the relative free energies of a set of charged analogues before choosing which to make.

## The benchmark

Status: **needed**.

Use pairs of charged ligands with experimental affinities, and hold out a set of pairs that were not used to fit the correction. Reference values come from calculations in larger boxes, with the same force field and sampling settings. Report the error against experiment with and without the correction, and time one perturbation on one H100.

## What exists today

Published corrections for charged ligands are used in some free energy workflows. They reduce the bias but are usually fitted to a few systems, and their accuracy on new charge patterns is not well established. Many campaigns avoid charged transformations altogether, which limits their coverage.

## Where to start

Measure the finite-size effect on a few systems with several box sizes, and fit a simple correction to these. Test it on held-out ligands with other charge patterns. Check that the correction does not depend on the water model you chose, or state the dependence. Publish the correction as a function with its inputs documented, so others can apply it to their own runs.

## What counts

Meeting all targets earns full credit. Partial credit goes to a correction that meets the error reduction target on held-out pairs, even if the residual target is missed.
