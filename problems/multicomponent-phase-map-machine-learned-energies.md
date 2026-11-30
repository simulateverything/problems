---
id: multicomponent-phase-map-machine-learned-energies
title: Phase maps for multicomponent alloys using learned energies
short: A way to map which phases an alloy with four or more metals forms, using a fast learned energy model in place of many quantum calculations.
field: materials
tags:
- phase-diagrams
- machine-learned-potentials
- multicomponent-alloys
- high-entropy-alloys
- calphad
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Designers of high-entropy alloys could predict which phase forms at each composition before making samples, reducing the number of trial melts.
target:
- metric: Share of 30 measured four-metal alloys for which the predicted main phase at the stated temperature matches the measurement
  goal: ≥ 75 %
- metric: Mean absolute error in formation energy against DFT on 500 blind multicomponent structures
  goal: ≤ 20 meV per atom
- metric: Wall time for a phase map over a 20 × 20 composition grid for one four-metal system, one H100 GPU plus one 64-core CPU node
  goal: ≤ 48 h
compute: A few thousand DFT calculations of random and ordered multicomponent cells, plus GPU training and CPU sampling for the phase map.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the DFT energies used to train the learned model.
- name: pycalphad
  url: https://github.com/pycalphad/pycalphad
  note: Gives a CALPHAD-style framework to combine energies into phase maps.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

High-entropy alloys mix four or more metals, and the number of possible phases and arrangements is very large. Phase maps for them are normally built from thermodynamic databases, which exist for few such systems, or from experiments, which are slow. Quantum calculations can give the energies, but a random mixture of many metals needs many large cells to sample properly.

This problem asks for a method that uses a learned energy model, trained on quantum data for random and ordered multicomponent structures, to predict the main phase of a four-metal alloy across a composition grid. The predictions should match measured phases for a set of known alloys, and the energy model should be accurate on blind structures.

The difficulty is that a learned model can be accurate on average but wrong for the few structures that set a phase boundary.

## Why it matters

Groups designing high-entropy alloys for coatings or structural parts need to know which alloys will form a single solid solution. On day one they would use the phase map to choose a short list of compositions to make and test.

## The benchmark

Status: **needed**.

Energies come from DFT with fixed settings on random and ordered multicomponent cells. The main phase is compared with 30 measured four-metal alloys from the literature, at a stated temperature. A blind set of 500 multicomponent structures is generated after the code is frozen and labelled by the benchmark keepers. Reference hardware is one H100 GPU for training and one 64-core CPU node for sampling.

## What exists today

CALPHAD databases for some high-entropy systems exist, and machine-learned models for multicomponent alloys have been reported. Most studies cover a few compositions chosen by the authors, and the link between energy accuracy and phase prediction is rarely tested. A benchmarked phase map for four-metal alloys with a blind check is not yet established.

## Where to start

Begin with a ternary system where the phases are well measured, and train an energy model on random and ordered cells. Check its error on blind structures. Compute the phase map for the ternary, and compare with the measurements. Add the fourth metal, then check how the error changes. Keep the blind set aside, and record which phase boundaries are sensitive to the energy error.

## What counts

A solution meets the target if the phase-match rate and the energy error hold on the benchmark within the time limit. Partial credit goes to a phase map for one four-metal system that matches at least 75 % of its measured compositions.
