---
id: gpu-calorimeter-shower-simulation
title: GPU simulation of particle showers in calorimeter detectors
short: A fast simulator of the particle showers that build up inside a detector's calorimeter, running many events at once on a graphics card.
field: nuclear
tags:
- detector-simulation
- calorimeter
- showers
- gpu
- geant4
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Detector teams could simulate the large sample of events needed for calibration and analysis in days instead of months, and test new detector designs more often.
target:
- metric: Energy deposited in each calorimeter cell vs Geant4 on 2000 fresh electron and photon events at 1 to 100 GeV, mean relative error
  goal: ≤ 2 %
- metric: Shower shape (lateral and longitudinal width) vs Geant4 on the same events, mean relative error
  goal: ≤ 3 %
- metric: Wall time for 10⁶ showers of 10 GeV electrons, one H100 GPU
  goal: ≤ 15 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Millions of showers, each with thousands of particle steps in dense material. Hours on one GPU for a full detector sample.
starting_points:
- name: Geant4
  url: https://geant4.web.cern.ch
  note: The standard open toolkit for simulating particles in matter, used here as the reference for accuracy.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a high-energy particle enters a dense block of material, it creates a shower of many lower-energy particles. The calorimeter in a detector measures the energy of these showers. Accurate simulation of each shower follows every particle through the material, which is slow. Detector experiments need very large numbers of simulated events, and this cost limits how many designs and calibrations a team can test. The ask is an open shower simulator that runs on a graphics card, reproduces Geant4 energy and shape distributions on fresh events, and speeds up the work by a large factor.

## Why it matters

Detector teams use simulated showers to calibrate their instruments and to plan new detectors. On day one, a team generates a sample of simulated events for a calibration study and compares the energy response with real data.

## The benchmark

Status: **needed**.

The reference is Geant4 run with the same geometry and physics list on 2000 fresh electron and photon events, generated after the simulator is frozen. Benchmark keepers hold back a blind set of these events, and the author does not see the reference output. The harness compares cell energies and shower shapes on that set, and times 10⁶ showers on one H100 GPU.

## What exists today

Geant4 is the standard full simulation and is accurate across a wide range of energies. Faster parameterised shower models are used in some experiments, at the cost of accuracy in detail. GPU shower simulators exist in research form, and they are not yet general enough for every detector geometry.

## Where to start

Start with a simple homogeneous block of one material and electrons at one energy. Compare the longitudinal profile with Geant4. Add a second material, and a sampling structure with layers. Then run the blind events and time each stage.

## What counts

Meeting the target means passing all four lines on the blind events. Partial credit goes to a GPU simulator that matches Geant4 cell energies within 5 % for a homogeneous block and a sampling calorimeter.
