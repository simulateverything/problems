---
id: periodic-solid-state-nmr-shifts
title: Solid-state NMR shifts for crystals, from periodic quantum calculations
short: Predicts the NMR signals of a crystalline solid, which tell chemists how molecules pack, using a fast method that works on the whole repeating crystal.
field: chemistry
tags:
- solid-state-nmr
- crystal
- periodic-dft
- chemical-shift
- crystallography
difficulty: 64
benchmark: needed
status: open
reviewed: false
unlocks: Pharmaceutical teams could check which crystal form a drug has from its solid-state NMR spectrum, using a predicted spectrum rather than a set of reference samples.
target:
- metric: Mean absolute error of predicted 13C shifts vs measured solid-state spectra of held-out crystals
  goal: ≤ 2 ppm
- metric: 'Pass/fail: prediction distinguishes two known polymorphs of a held-out drug molecule by their predicted shift patterns'
  goal: 'Yes'
- metric: Wall time for one crystal of 200 atoms in the repeating unit, one 64-core CPU node
  goal: ≤ 12 hours
compute: A crystal calculation needs periodic quantum chemistry on a unit cell of a few hundred atoms. A single structure takes hours on a CPU node.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open-source periodic DFT code, a base for shielding calculations in crystals.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a crystal, the same molecule can pack in more than one way, and each packing is a different solid form, called a polymorph. Solid forms differ in stability, solubility and how a drug behaves in the body. Solid-state NMR can tell polymorphs apart, because the signals shift with the packing.

Predicting those signals needs quantum calculations on the whole repeating crystal, since neighbours shift the signals. Current periodic methods are accurate but costly, and their setup is delicate for flexible molecules.

The task is to build a periodic method that predicts solid-state shifts for crystals to a stated accuracy, and to show that it separates known polymorphs of held-out molecules.

## Why it matters

Pharmaceutical solid-form scientists would use it on day one to check which form a sample is in, and to decide which forms to study further. It is a route to fewer reference samples and quicker decisions about manufacturing.

## The benchmark

Status: **needed**.

Reference data are measured solid-state carbon spectra of crystalline molecules from the published literature, and known polymorph pairs with their measured spectra. The benchmark keepers hold out molecules and polymorphs not used in tuning. The harness reports shift errors and the polymorph test on the stated CPU node.

## What exists today

Periodic DFT with shielding calculations is available in several open codes. It gives good shifts for many crystals, at a cost that limits how many structures can be checked. Fast empirical predictors exist for specific drug classes, but they are less general, and few are tested on polymorphs held out from training.

## Where to start

Start with a crystal of a small rigid molecule with two well-studied polymorphs. Compute shielding with an existing periodic code on the experimental structure. Check the shift error and the polymorph separation. Then add larger and more flexible molecules. Use the same functional and basis across tests, so that changes can be traced. Record every setting, since periodic results are sensitive to them.

## What counts

Meets the target if the shift line, the polymorph test and the timing line all hold on held-out crystals. Partial credit goes to a method that gets shifts within target but fails the polymorph test, reported honestly.
