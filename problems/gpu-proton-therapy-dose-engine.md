---
id: gpu-proton-therapy-dose-engine
title: GPU proton dose engine checked against Geant4
short: A fast dose calculator for proton cancer treatment plans, checked against a slow but accurate reference code.
field: medicine
tags:
- radiotherapy
- proton
- dose calculation
- monte carlo
- gpu
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Medical physicists could recheck a proton plan after each daily setup change, instead of waiting for an overnight calculation.
target:
- metric: Gamma pass rate (2%/2 mm) of 3D dose vs Geant4 reference on held-out treatment plans
  goal: ≥ 95%
- metric: Depth of the 80% distal dose point vs Geant4 for held-out beams, mean absolute error
  goal: ≤ 1 mm
- metric: Wall time for one prostate plan dose to 2% statistical uncertainty, one H100 GPU
  goal: ≤ 60 s
- metric: 'Licence and build: OSI-approved licence, builds from source'
  goal: Pass/fail
compute: A few months of GPU engineering. Reference Geant4 runs need a CPU cluster, and testing needs one H100 GPU.
starting_points:
- name: Geant4
  url: https://geant4.web.cern.ch
  note: Open toolkit for particle transport, used here as the accuracy reference.
- name: TOPAS
  url: https://www.topasmc.org
  note: Geant4-based tool for setting up radiation therapy beams and geometries.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Radiotherapy aims beams of radiation at a tumour. Before treatment, a planning system predicts how the dose spreads through the patient's body, so that the planner can choose beam angles and strengths. Protons stop at a set depth, which makes them useful for sparing healthy tissue, but that depth is very sensitive to tissue density.

Monte Carlo methods simulate large numbers of particles one by one. They are the accurate choice, but a full plan can take hours on a cluster. Faster approximate methods are used in clinics, and they can be less accurate in lung or near bone.

The problem is to build a GPU dose engine for protons that matches a Geant4 reference on held-out plans, with the gamma test and depth limits above, and finishes one plan in about a minute.

## Why it matters

Medical physicists check every treatment plan before a patient is treated. A faster and accurate engine lets them recalculate plans on hospital hardware after setup changes, or compare more beam options.

## The benchmark

Status: **needed**.

Reference data are Geant4 simulations of proton beams in water and in patient CT phantoms, with beam setups defined in TOPAS and physics lists fixed before the code is frozen. Benchmark keepers generate a held-out set of beam arrangements and phantoms after the code is frozen, and score them once. The harness computes gamma pass rates and depth points against the reference, and times one plan on the stated GPU.

## What exists today

Geant4 and TOPAS are accurate, but they are slow for plan-scale dose calculations and usually run on clusters. Clinical planning systems are fast, but they are closed and their accuracy in complex tissue is a known concern for approximate methods. Some open GPU codes exist for research, but validation across many held-out plans against Geant4 is limited.

## Where to start

Start with a single-beam dose calculation in water, and check it against Geant4 for range and lateral spread. Port the transport kernel to a GPU, with a fixed step size and a simple tissue model. Add CT-based density next. Run the gamma test on a few plans before measuring time. Use TOPAS to set up beam geometry so that the inputs match the reference exactly.

## What counts

Meeting the gamma and depth lines on held-out plans within the time limit is a full win. Partial credit for a correct single-beam dose in water, or for accurate plans that finish in under ten minutes on one GPU.
