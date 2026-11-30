---
id: condensed-phase-ir-spectra-md
title: Infrared spectra of liquids from simulated molecular motion
short: Predicts the infrared spectrum of a liquid by simulating how its molecules move and interact, not just a single molecule in isolation.
field: chemistry
tags:
- infrared
- liquids
- molecular-dynamics
- dipole
- machine-learning
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could predict how a solvent or a hydrogen-bonding molecule changes its infrared bands, which affects how they read measurements of real samples.
target:
- metric: Mean absolute error of the main band positions vs measured infrared spectra of held-out liquids
  goal: ≤ 20 cm⁻¹
- metric: 'Pass/fail: predicted water band shape matches measured spectra in the stretching and bending regions'
  goal: 'Yes'
- metric: Wall time for 100 ps of simulation with a learned dipole model for a 500-atom liquid box, one H100 GPU
  goal: ≤ 2 days
compute: Needs long molecular dynamics runs with a learned potential and a learned dipole model, and a spectral analysis of the dipole fluctuations. The runs are long and must be repeated for each liquid.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source molecular dynamics toolkit that can run the long liquid simulations needed.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Infrared spectra of liquids differ from those of isolated molecules. Neighbouring molecules shift and broaden the bands, and hydrogen bonds change them strongly. A gas-phase prediction can miss the shape a chemist actually measures in solution.

A full simulation of the liquid with quantum accuracy is too costly for long runs. Learned potentials are fast, but a learned dipole model is also needed to get the intensities right, and it must be tested on liquids it was not trained on.

The task is to build a learned workflow that predicts the infrared spectrum of a liquid from simulation, with accuracy stated on held-out liquids and the water test as a fixed check.

## Why it matters

Physical chemists studying solvents and electrolytes would use it on day one to interpret infrared measurements of liquids and to test how a solvent changes a bond's vibration.

## The benchmark

Status: **needed**.

Reference data are measured infrared spectra of held-out liquids from the published literature and public data, with the water spectrum as a fixed test. The benchmark keepers hold out liquids not used in training. The harness reports band-position error and the water shape test on one H100 GPU, after the same spectral processing is applied to simulated and measured data.

## What exists today

Ab initio and learned-potential spectra of liquids exist for water and a few simple liquids. They show the main features but are typically tested on a small set of systems, and dipole models vary in quality. Long runs for many liquids are costly, and few tools are open and tested on a broad held-out set.

## Where to start

Begin with water, where measured spectra are dense and widely used as a test. Train a learned potential and a learned dipole model on reference data for water. Run the simulation, compute the dipole spectrum, and compare with measurement. Then add a second liquid, held out from training. Keep the spectral processing fixed for all tests, and report the sensitivity to simulation length.

## What counts

Meets the target if the band line, the water test and the timing line all hold on held-out liquids. Partial credit goes to a workflow that passes the water test but misses the band-position target on other liquids, reported clearly.
