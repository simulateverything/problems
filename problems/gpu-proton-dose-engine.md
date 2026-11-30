---
id: gpu-proton-dose-engine
title: A GPU dose engine for proton therapy treatment planning
short: A fast simulator of the dose that a proton beam deposits in a patient, for planning treatments in a clinically useful time.
field: nuclear
tags:
- proton-therapy
- dose-calculation
- monte-carlo
- gpu
- radiation
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Planners could check several beam options per patient in one sitting, with a dose calculation close to the most accurate reference.
target:
- metric: Dose in 30 measured depth profiles and detector arrays vs measured dose, mean absolute error relative to the maximum dose
  goal: ≤ 2 %
- metric: Dose distribution in 10 fresh patient plans vs a Geant4 reference run, gamma pass rate at 2 %/2 mm
  goal: ≥ 95 %
- metric: Wall time for one clinical plan with 10⁷ histories, one H100 GPU
  goal: ≤ 3 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Millions of proton histories per plan, each traced through the patient's computed tomography image. Minutes on one GPU per plan.
starting_points:
- name: Geant4
  url: https://geant4.web.cern.ch
  note: The reference toolkit for proton transport, used to check the dose on fresh patient plans.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Proton therapy aims a beam at a tumour and stops it there, which spares tissue beyond it. The planner must know the dose at every point, and that depends on how the protons scatter and lose energy in the patient's tissue. Accurate Monte Carlo calculations take hours on a CPU cluster, while clinics need an answer within minutes. Faster dose algorithms exist, but they rely on approximations that can be wrong near tissue interfaces. The ask is an open dose engine that runs a clinical plan on one GPU in minutes, and matches measured depth doses and a Geant4 reference on fresh patient plans.

## Why it matters

Clinical physicists and planners compare beam options for each patient. On day one, a planner runs the engine on a new plan and reads the dose to the target and to the organs at risk.

## The benchmark

Status: **needed**.

Reference values are measured depth doses and detector arrays from proton beams, from published commissioning data. Ten fresh patient plans, computed with Geant4 after the engine is frozen, form a blind, held-out set kept by benchmark keepers, and the author does not see the reference plans. The harness compares the depth doses and the gamma pass rate on the plans, and times one plan on one H100 GPU.

## What exists today

Clinical proton dose algorithms are in use, and most rely on analytic or pencil-beam approximations. Monte Carlo codes are more accurate, but they are slow for routine planning. GPU Monte Carlo dose engines are used in some centres, and open tools with a published test on fresh plans are fewer.

## Where to start

Start with a water phantom and a single proton beam. Compare the depth dose with the measured curve. Then add a heterogeneous phantom with a bone-like insert, and compare against Geant4. Build the patient CT reader next, and test on a few patient plans before running the blind set.

## What counts

Meeting the target means passing all four lines on the blind plans. Partial credit goes to an engine that matches the measured depth doses within 2 % in water, with a documented plan-level pass rate.
