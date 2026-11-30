---
id: fold-and-catalytic-motif-design-check
title: Enzyme-like designs that fold and keep their active site
short: A design tool that proposes a new protein shape and sequence with a chosen active site, and checks that the design still folds as planned.
field: biology
tags:
- enzyme design
- motif scaffolding
- protein design
- active site
- validation
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Enzymes for new reactions could be designed from a sketch of the active site, and screened on a computer before any protein is made.
target:
- metric: Motif RMSD of the placed catalytic residues in the predicted structure of the designed sequence, 300 held-out motifs
  goal: ≤ 1.0 Å for at least 50% of designs
- metric: 'Scaffold self-consistency: RMSD between the designed backbone and the structure predicted from its designed sequence'
  goal: ≤ 2.0 Å for at least 70% of designs
- metric: 'Stability screen: molecular dynamics over 100 ns, backbone RMSD on one H100 GPU'
  goal: ≤ 3.0 Å for at least 60% of the designs passing the first two tests
- metric: Wall time for one design run, end to end, one H100 GPU
  goal: ≤ 6 h
compute: Generating and checking one design takes a few GPU-hours. A full benchmark campaign needs thousands of GPU-hours.
starting_points:
- name: RFdiffusion
  url: https://github.com/RosettaCommons/RFdiffusion
  note: Motif scaffolding support for placing fixed functional residues on a new backbone.
- name: ProteinMPNN
  url: https://github.com/dauparas/ProteinMPNN
  note: Fast sequence design for a fixed backbone, used in the self-consistency check.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for the stability screen.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An enzyme works because a few residues in its active site hold a reactant in the right place. Designing a new enzyme means building a stable frame around those residues, so that they stay in position. Modern tools can scaffold a motif, but a shape that looks right on paper may not fold, or may move the active site out of place once it is a real protein.

The problem is that the checks are easy to fool. A structure predictor can return a confident model for a sequence that does not really fold as designed. A molecular dynamics run may last too short a time to show drift. Honest checks have to be stricter than the design step itself.

The task is to build an open pipeline that designs a scaffold for a given motif and then runs layered checks: self-consistency, predicted placement of the motif, and a stability screen. It should report how many designs pass each check, not only the best one.

## Why it matters

Enzyme designers and biochemists who want new catalysts for synthesis or for breaking down pollutants. They use it on day one to turn a sketch of a reactive site into a short list of designs to test in the lab, with the checks already applied.

## The benchmark

Status: **needed**.

Use a set of natural active sites with known geometry, and hold out a motif set that was not used to tune the design method. Count the designs at each stage of the pipeline and report pass rates at each check, using fixed predictors and fixed MD settings. Motif placement is measured against the reference geometry, and MD runs are timed on one H100.

## What exists today

Motif scaffolding tools have produced some designs with the active site in place, and fold-and-check pipelines exist in research settings. Pass rates vary widely by motif, and many designs that pass a predictor fail the stability screen. The final choice of designs is usually made by hand, and an open, documented pipeline with published pass rates across many motifs is still uncommon.

## Where to start

Start from a motif-scaffolding tool and a sequence design tool, and wire them together with a fixed set of predictors. Keep the thresholds fixed before you run the held-out motifs, and do not tune them on the test set. Run short molecular dynamics first to cut obvious failures, then run longer runs on the survivors. Record every design, including those that fail, so the pass rates are honest.

## What counts

Meeting all targets earns full credit. Partial credit goes to a pipeline that reaches the self-consistency target and reports honest pass rates for the motif placement step, even if the stability target is missed.
