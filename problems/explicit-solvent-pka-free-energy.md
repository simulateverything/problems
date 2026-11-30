---
id: explicit-solvent-pka-free-energy
title: Acid dissociation constants from explicit-solvent free energy calculations
short: Predicts how strongly a molecule gives up a proton in water, by simulating the water molecules around it rather than treating water as a smooth background.
field: chemistry
tags:
- pka
- free-energy
- explicit-solvent
- enhanced-sampling
- acidity
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Chemists designing drugs and catalysts could predict the protonation state of a candidate at body or reaction pH, before making it.
target:
- metric: Mean absolute error of pKa vs measured values, held-out drug-like acids and bases
  goal: ≤ 0.5 pKa units
- metric: Wall time for one pKa prediction for a 40-atom molecule, one H100 GPU
  goal: ≤ 1 day
- metric: 'Pass/fail: method runs from a starting structure with no per-molecule tuning of the sampling'
  goal: 'Yes'
compute: Each prediction needs free energy calculations on the protonated and deprotonated forms, with enhanced sampling and many water molecules. A day on one GPU is a realistic scale.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source molecular dynamics toolkit that can run the solvent simulations needed.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A molecule's pKa tells you the pH at which half of it is charged. Charge state decides how a drug binds, how it crosses membranes, and which form a reaction uses. Small shifts in pKa can change a drug's behaviour a lot.

Free energy calculations in explicit water can predict pKa from first principles. They need enhanced sampling, since the water must rearrange around the charge, and they are sensitive to how that sampling is set up.

The task is to build a workflow that predicts pKa for drug-like acids and bases from explicit-solvent free energies, with error stated on molecules held out from tuning.

## Why it matters

Medicinal chemists would use it on day one to find the charge state of a candidate at physiological pH. Catalysis chemists would use it to compare proton-transfer steps in different solvents.

## The benchmark

Status: **needed**.

Reference data are measured pKa values from the published literature and public chemistry databases, for drug-like acids and bases. The benchmark keepers hold out a set of molecules that does not overlap with the tuning set. The harness reports pKa error on held-out molecules and the run time on one H100 GPU.

## What exists today

Explicit-solvent free energy methods can give pKa within about one unit for some molecules, and open tools exist for setting them up. They need expert choices in sampling and setup, and errors can be large for molecules with several titratable sites. Fast empirical pKa predictors are used in practice but are weaker for new chemistry.

## Where to start

Begin with a single small acid with a well-measured pKa. Run enhanced sampling on the protonated and deprotonated forms and compute the free energy difference. Check convergence by repeating with different random seeds. Then test on a set of acids held out from the first tuning. Keep the sampling settings fixed across molecules, and report which molecules need extra care.

## What counts

Meets the target if the error, timing and no-tuning lines all hold on held-out molecules. Partial credit goes to a workflow that meets the error line for one class of acids or bases, stated clearly.
