---
id: learned-electron-phonon-coupling-surrogate
title: A surrogate for momentum-resolved electron-phonon coupling
short: A learned model that predicts how strongly electrons scatter off lattice vibrations at each momentum, to replace costly first-principles runs.
field: quantum-matter
tags:
- electron-phonon coupling
- surrogate
- machine learning
- momentum resolved
- band structure
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Screening of materials for superconductivity and transport could use the surrogate for the coupling, then check the best candidates with full calculations.
target:
- metric: Electron-phonon coupling constant vs a converged first-principles reference on held-out structures, relative error
  goal: ≤ 10 %
- metric: Momentum-resolved coupling on a dense grid vs the reference, relative error in the averaged coupling
  goal: ≤ 5 %
- metric: Time to predict the coupling for 1,000 structures, one H100 GPU
  goal: ≤ 10 min
compute: Training data from many first-principles phonon and coupling calculations, which is the costly part. The surrogate is cheap to evaluate.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open code for first-principles electron-phonon calculations, the source of training and held-out data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electron-phonon coupling controls the superconducting transition temperature of many metals and sets how fast they lose heat. Computing it from first principles means a phonon calculation and a sum over electron states on a fine grid, which takes hours to days per material.

A learned surrogate could predict the coupling from the crystal structure and band information, after training on many materials. That would make screening far faster. The risk is that the surrogate learns the common cases and fails on unusual structures, which are often the interesting ones.

The task is a surrogate for the momentum-resolved electron-phonon coupling of metals, trained on first-principles data. It must be tested on held-out structures, including unusual ones, and must report errors that hold for the screening use.

## Why it matters

Researchers who search for new superconductors and thermal materials need coupling estimates for many compounds. A surrogate that is accurate on held-out structures makes that search practical.

## The benchmark

Status: **needed**.

Reference data come from converged first-principles electron-phonon calculations for held-out structures, chosen after the surrogate is frozen and including some with unusual bonding. The benchmark compares the coupling constant and its momentum-resolved values with those references. The harness reports the errors on the held-out set and the prediction time for 1,000 structures on one reference GPU.

## What exists today

First-principles electron-phonon codes are mature and accurate, but they are slow for screening. Some machine-learned estimates exist for particular classes of materials, with good accuracy inside those classes. Accuracy across unusual structures and momentum-resolved values is less established.

## Where to start

- Collect converged coupling data for a simple class of metals, and train a simple model on structure features.
- Test on held-out structures from the same class.
- Add structures with unusual bonding, and report the error there.
- Add the momentum-resolved output, and check it on a dense grid.

## What counts

Meeting the coupling and momentum-resolved targets on the held-out structures earns full credit. A surrogate that is accurate for one class of metals, with honest errors outside it, earns partial credit.
