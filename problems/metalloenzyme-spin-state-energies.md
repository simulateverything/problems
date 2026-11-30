---
id: metalloenzyme-spin-state-energies
title: Spin-state energies for metal sites in enzymes, reliable enough to use
short: A method that works out which spin state a metal centre in an enzyme prefers, and how much energy separates the options.
field: biology
tags:
- metalloenzymes
- spin states
- transition metals
- quantum chemistry
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Metal-containing enzymes, which are common drug targets, could be modelled in their right spin state, so their reaction barriers are not off by a large margin.
target:
- metric: Spin-state energy gaps against a high-level reference (DLPNO-CCSD(T) or better) on held-out metal sites
  goal: MAE ≤ 3 kcal/mol
- metric: Fraction of held-out metal sites where the lowest spin state matches the reference
  goal: ≥ 90%
- metric: Time per metal site with a 150-atom quantum region, one 32-core CPU node
  goal: ≤ 48 h
compute: Building the reference set needs thousands of high-level calculations. A spin-state screen for one site should take days on a single node.
starting_points:
- name: ORCA
  url: https://www.faccts.de/orca
  note: Quantum chemistry package with DLPNO-CCSD(T) and spin-state tools, used for references.
- name: Psi4
  url: https://psicode.org
  note: Open quantum chemistry package with spin and open-shell support.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many enzymes contain metal atoms, such as iron or copper, that carry unpaired electrons. Those electrons can sit in several spin arrangements, and the energy gaps between them are often only a few kcal/mol. A wrong spin state gives a wrong reaction barrier, sometimes by a large margin, and the error is hard to spot from the output alone.

Density functional methods are fast enough for enzyme-sized models, but they are known to favour the wrong spin state for some metal sites. High-level wavefunction methods are more reliable, but they are too slow to run on a whole model. Checking which functional to trust usually means a long comparison for each metal type.

The problem asks for a method that finds the lowest-energy spin state of a metal site in an enzyme model, with energy gaps that match a high-level reference within a stated error. It should cover the common metal types in enzymes, and it should say when the gap is too small to decide.

## Why it matters

Drug design groups that work on metalloenzymes need the right spin state before they can trust a reaction barrier. On day one, a team would screen the spin states of a metal site in a target enzyme and see which one a reaction model should use.

## The benchmark

Status: **needed**.

Reference gaps come from high-level calculations, DLPNO-CCSD(T) or better, on small metal sites cut from enzyme structures, generated with an open or academic code such as ORCA. Sites are held out by metal type and ligand set, and a blind set generated after the method is frozen gives the final score. The harness reports spin-gap errors and the fraction of correct lowest states, and times one site on one 32-core CPU node.

## What exists today

Density functional methods are used widely for metal sites, and several functionals are known to be more reliable than others for particular metals. Their spin-state errors can exceed several kcal/mol for some sites. Wavefunction references are the most accurate but cannot be run on full enzyme models, and few open benchmarks cover the metal types found in enzymes.

## Where to start

Build a set of metal-site models cut from enzyme structures, with high-level reference gaps. Compare density functionals and a double-hybrid method on this set, then train a correction for the chosen functional on the metal type. Flag sites where the gap is small. Validate on metal types held out from the fit, and report the cost of each level.

## What counts

Full credit needs the gap, correct-state and runtime targets on the blind set. Partial credit goes to a method that meets the gap target for one metal type and flags the rest honestly.
