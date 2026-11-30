---
id: tube-model-polydisperse-relaxation-solver
title: Tube-model solver for relaxation of melts with broad chain-length spread
short: A fast solver that predicts how a melt relaxes after flow, for real plastics whose chains come in many lengths.
field: soft-matter
tags:
- tube model
- polydisperse
- relaxation
- constitutive model
- polymer melt
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could predict how a melt with a broad spread of chain lengths relaxes, without a full simulation for each grade.
target:
- metric: Linear relaxation spectrum (storage and loss moduli) against measured data for three polydisperse polyethylene grades
  goal: ≤ 15 % mean error over the frequency range
- metric: Relaxation time of the longest chains, against the measured value, for the same grades
  goal: ≤ 25 % error
- metric: Wall time for one full spectrum, one 64-core CPU node
  goal: ≤ 1 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: A laptop CPU is enough for each spectrum. Validation needs measured data sets, which are public in the literature.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The tube model is a picture of a long polymer chain as trapped in a tube made by its neighbours. The chain can only escape by sliding along the tube, which takes time. The model predicts how stress relaxes after the melt is pushed. It works well for narrow chain-length spreads, where all chains behave alike.

Real plastics have a broad spread of lengths, and short chains relax faster and act as a solvent for long ones. This coupling is hard to write down exactly. Simplified versions give the right shape for the spectrum but often miss the long-time tail that matters for processing.

The task is a solver that handles a broad chain-length spread, returns the full relaxation spectrum and matches measured data. It should be fast enough for design studies and be checked on grades that were not used in building it.

## Why it matters

Process engineers use relaxation spectra to predict die swell and sag in extrusion. On day one, a fast solver gives them the spectrum for a candidate grade in a minute, without a lab measurement.

## The benchmark

Status: **needed**.

The reference is published linear viscoelastic data for several polydisperse polyethylene grades, plus their molecular weight distributions from size-exclusion chromatography. The held-out part is a set of grades not used to set the model constants. The harness compares the computed moduli with the measured ones and reports the run time on one CPU core set.

## What exists today

Tube-based constitutive models, including versions for polydisperse melts, are established and implemented in several research codes. They match narrow-spread melts well. Accuracy for broad spreads, and at the longest relaxation times, is more uneven, and fitting constants is often done grade by grade.

## Where to start

Start with a narrow-spread melt and reproduce its known spectrum from a simple tube model. Add the chain-length distribution from measured size-exclusion data, and include the coupling between short and long chains. Compare the spectrum for one broad grade. Fit a small number of constants on training grades and test on held-out ones.

## What counts

A solver meets the target if it passes the spectrum, longest-relaxation and run-time lines on held-out grades. Partial credit goes to a solver that passes the spectrum line for narrow-spread grades.
