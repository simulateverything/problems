---
id: ring-polymer-rates-proton-transfer
title: Ring-polymer molecular dynamics rates for proton transfer
short: A simulation method that gives quantum-corrected reaction rates for proton transfer, where the light atom's quantum behaviour matters most.
field: chemistry
tags:
- ring polymer molecular dynamics
- proton transfer
- quantum rates
- tunnelling
- simulation
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Proton-transfer rates in complex molecules could be computed with quantum corrections at a cost close to classical simulation, instead of with ad hoc tunnelling factors.
target:
- metric: Mean absolute error in log10 of proton-transfer rate constants between 200 and 400 K versus experimental or converged quantum reference rates, held-out reactions
  goal: ≤ 0.3 log10 units
- metric: Mean absolute error in kinetic isotope effects for held-out proton and deuteron transfers versus experimental values
  goal: ≤ 0.2 log10 units
- metric: Wall time for one rate constant from ring-polymer simulation of a 15-atom reaction with 32 beads, one 32-core CPU node, given a machine-learned or quantum potential
  goal: ≤ 48 h
compute: Several CPU-months to build and test the method. Each rate needs long simulations with many beads, and the potential energy surface costs most.
starting_points:
- name: i-PI
  url: https://github.com/i-pi/i-pi
  note: Open path-integral and ring-polymer molecular dynamics driver that can run the simulations.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for structures and energies used to connect the potential to the driver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Proton transfer is among the fastest and most quantum of reactions. The proton is light enough that its quantum behaviour, including tunnelling and zero-point motion, changes the rate by large factors. Classical simulation misses these effects, and simple tunnelling factors are often wrong for flexible or hydrogen-bonded systems.

The problem is to build a ring-polymer molecular dynamics approach for proton transfer that gives rate constants close to converged quantum references on held-out reactions, and that treats the isotope effects consistently. The method must run within a budget that is practical for molecules of about 15 atoms, using a potential energy surface that is either quantum-level or learned.

A reliable method would give kinetics groups quantum-corrected rates for the proton-transfer steps in their mechanisms.

## Why it matters

Kinetics groups studying acid-base and tautomer steps in atmospheric and biological chemistry need proton-transfer rates. On day one, a group could compute the rate of a proton shift in a candidate intermediate and see whether it is fast enough to matter in their mechanism.

## The benchmark

Status: **needed**.

Reference rates come from experimental measurements and from converged quantum dynamics on published proton-transfer reactions, collected before the method is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of tuning. The harness reports the rate and isotope effect errors on that set, and times one rate on one 32-core CPU node.

## What exists today

Ring-polymer methods are used in some proton-transfer studies and reproduce quantum rates for small systems. Their accuracy for larger molecules depends on the potential and on the number of beads, and the cost rises with the bead count. Simpler tunnelling corrections are faster but less accurate for flexible systems.

## Where to start

Start with a small proton-transfer reaction with a converged reference rate, and run ring-polymer simulations with an increasing number of beads until the rate converges. Compare the rate and the isotope effect with the reference. Then test a second reaction with a different barrier shape. Check the cost per rate and reduce it by choosing the bead number carefully.

## What counts

A submission meets the target if held-out rates are within 0.3 log10 units, isotope effects within 0.2 log10 units, and one rate for a 15-atom reaction takes 48 hours or less on one 32-core node. Partial credit goes to a converged rate for one reaction and to a bead-number study on a held-out reaction.
