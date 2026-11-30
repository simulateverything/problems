---
id: airway-aerosol-deposition-surrogate
title: Fast airway model of where inhaled particles land
short: A quick way to predict where an inhaled drug particle lands in the airways, checked against detailed airflow simulations.
field: medicine
tags:
- lungs
- aerosol
- airway
- inhaler
- deposition
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Inhaler designers could compare particle sizes and device settings across many airway shapes, including narrowed airways, during design.
target:
- metric: Regional deposition fraction (upper airways, bronchi, lower lungs) vs 3D CFD reference on fresh airway trees, mean absolute error
  goal: ≤ 0.03 of inhaled dose
- metric: Airflow pressure drop vs 3D CFD reference on fresh airway trees, mean relative error
  goal: ≤ 10%
- metric: Wall time for one inhalation of 100,000 particles, one 64-core CPU node
  goal: ≤ 60 s
compute: Each reference airway needs a 3D CFD run on a CPU cluster. Surrogate training needs a GPU for several days. Development takes months.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open CFD toolbox with particle tracking, used to produce the 3D reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inhaled medicines for asthma and lung disease work only if the particles land where they are needed. Particle size, breathing pattern and airway shape decide where each particle settles. Designers test inhalers on people and on physical models, but they also want to predict deposition before building anything.

The detailed method is 3D airflow simulation with particle tracking. It is accurate, but a single airway can take hours. Simple one-dimensional airway models are fast, but they cannot say where in the lung particles land.

The problem is to build a fast model that predicts deposition by lung region and the airflow pressure drop for airway shapes it has not seen, within stated limits of the 3D reference.

## Why it matters

Inhaler designers and drug-delivery teams would use the model to compare device settings and particle sizes across many airway shapes. They need answers during design, when changes are still cheap.

## The benchmark

Status: **needed**.

Reference data are 3D CFD runs with particle tracking in OpenFOAM, on airway trees taken from published anatomical studies or generated from branching rules, and in-vitro deposition measurements from published experiments for a subset. Benchmark keepers hold back a set of airway trees and particle conditions, generated after the code is frozen. The harness reports regional deposition and pressure drop against the reference, and times one inhalation on the stated CPU node.

## What exists today

3D CFD with particle tracking is the accurate reference and is used in research on inhaler design. It is slow, often hours per airway on a cluster. Reduced one-dimensional and lumped airway models are fast but cannot resolve where particles deposit. Open fast tools that are checked on new airway shapes are not common.

## Where to start

Build a parametric airway tree generator that follows published branching rules. Run OpenFOAM with particle tracking on a sample of trees and particle sizes. Start with a regression on simple features such as flow rate, particle size and branch angles. Add a graph neural network only if the regression misses regional differences. Check the model against in-vitro data for at least one geometry.

## What counts

Meeting the deposition and pressure-drop lines on fresh trees within the time limit is a full win. Partial credit for a model that gets total lung deposition right but not the regional split, or one that gets pressure drop right alone.
