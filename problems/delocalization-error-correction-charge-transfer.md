---
id: delocalization-error-correction-charge-transfer
title: Correcting delocalization error in charge-transfer reactions
short: A fix for a common density functional mistake that spreads electrons too far, which distorts energies for charge-transfer and ionization.
field: chemistry
tags:
- delocalization error
- charge transfer
- density functional theory
- ionization energy
- electron transfer
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Electron-transfer rates and ionization energies could be predicted reliably by standard density functional codes, opening up battery and photocatalyst studies.
target:
- metric: Mean absolute error in ionization energies and electron affinities of held-out organic molecules versus CCSD(T) or experimental values
  goal: ≤ 0.2 eV
- metric: Mean absolute error in charge-transfer excitation energies of held-out donor-acceptor complexes versus high-level reference values
  goal: ≤ 0.3 eV
- metric: Extra cost of the correction relative to a standard functional single point, one 16-core CPU node
  goal: ≤ 1.3 times the cost
compute: A few CPU-weeks to implement the correction and test it on reference sets. Reference calculations for donor-acceptor complexes are the main cost.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with density functional routines where a delocalization correction can be implemented and tested.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with reference coupled cluster and ionization calculations for checking the correction.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard density functionals tend to spread electrons over too many atoms. This delocalization error makes charge-transfer states too low in energy and makes ionization energies and electron affinities less accurate. The problem matters most for donor-acceptor pairs and for electron transfer in organic electronics and batteries.

The problem is to design a correction that reduces this spreading while keeping the rest of the functional's behaviour. The correction must not break the accuracy of standard thermochemistry, and it must work for molecules with several fragments, not just the simple cases used in its development.

A reliable fix would let materials and electrochemistry researchers use the same standard codes for both ground-state energies and charge-transfer processes.

## Why it matters

Battery and organic electronics researchers need ionization energies and electron affinities to predict redox potentials. On day one, a team could screen a set of candidate electron-transfer molecules and estimate their redox behaviour without switching to a more expensive method.

## The benchmark

Status: **needed**.

Reference ionization energies and electron affinities come from experimental values and coupled cluster calculations for small organic molecules, collected before the correction is frozen. Charge-transfer energies come from high-level calculations on donor-acceptor complexes. A held-out set of molecules is chosen once by the benchmark keepers. The harness reports the errors on those sets and the relative cost of the correction on one 16-core CPU node.

## What exists today

Range-separated hybrid functionals and several correction schemes reduce delocalization error and improve charge-transfer energies. They often trade this against worse thermochemistry or against cost, and the accuracy of ionization energies still varies with the molecule. Errors of several tenths of an electronvolt remain common for extended molecules.

## Where to start

Start with ionization energies of small organic molecules and measure the error of a standard functional. Add a correction that depends on the fractional occupation or on the density gradient, and test it on the ionization set. Then move to donor-acceptor complexes. Keep track of thermochemistry errors so that the correction does not trade one problem for another.

## What counts

A submission meets the target if held-out ionization and affinity errors are at or below 0.2 eV, charge-transfer errors at or below 0.3 eV, and the cost stays within 1.3 times a standard calculation. Partial credit goes to a correction that improves ionization energies alone and to a documented check that thermochemistry does not get worse.
