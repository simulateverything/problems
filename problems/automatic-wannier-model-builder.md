---
id: automatic-wannier-model-builder
title: Automatic Wannier tight-binding model builder
short: A tool that turns a standard quantum calculation of a crystal into a simple model of its electrons, with little manual setup.
field: electronics
tags:
- wannier-functions
- tight-binding
- dft-workflow
- band-structure
- automation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Anyone who studies a new channel material could get a reliable transport-ready model without a specialist spending weeks choosing projections by hand.
target:
- metric: Band energies of the Wannier model versus the DFT bands, over the valence and conduction bands within 2 eV of the Fermi level, for 100 test crystals (mean absolute error)
  goal: ≤ 10 meV
- metric: Fraction of the 100 test crystals that converge with no manual choice of projections, against a hand-tuned reference set
  goal: ≥ 90 %
- metric: Wall time for one crystal with 20 atoms on a 64-core CPU node, given a finished DFT run
  goal: ≤ 30 min
- metric: 'Pass/fail: outputs a standard Wannier model file that a transport code can read without edits'
  goal: Pass
compute: Mostly CPU time. Each crystal needs one ordinary DFT run, then a few minutes to an hour for the Wannier construction. No new quantum calculations beyond the standard DFT step are needed.
starting_points:
- name: Wannier90
  url: https://github.com/wannier-developers/wannier90
  note: The standard code for building maximally localised Wannier functions from DFT.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: An open DFT suite that supplies the input bands for the Wannier step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many transport and optical codes need a simple model of a crystal's electrons. It has a small set of orbitals per atom and a table of couplings between them. Such a model can be built from a standard quantum calculation, but only if someone picks the right starting orbitals and freezes the right energy window. Those choices are often done by hand, and a bad choice gives a model that looks fine but misses key bands.

This problem asks for a tool that chooses these settings automatically. Given the output of a standard density functional calculation, it should propose the projections and energy windows, build the Wannier model, check its band energies against the original calculation, and flag any crystal where the model is not trustworthy.

The physics is well known. The difficulty is in robust, unattended choices across many crystal types, including metals, oxides and layered materials, where the usual defaults fail.

## Why it matters

Materials and device teams use these models to feed transport and band-structure codes. A reliable automatic builder lets a group screen many candidate channel materials, rather than tuning each one by hand.

## The benchmark

Status: **needed**.

Reference data are band structures from a standard DFT code on 100 crystals taken from public materials databases, with a hand-tuned Wannier model for each as the baseline. The set is split: 60 crystals are visible during development, and 40 are chosen after the code is frozen, from a database snapshot taken later.

The harness reports the band-energy error in the energy window, the fraction of crystals converged without manual input, and the wall time on one 64-core CPU node.

## What exists today

Wannier90 builds these models well when a user supplies good projections, and it has tools for checking them. Automatic projection choice is partly supported in several workflow packages, but the defaults still fail on many transition metal and layered systems. Users commonly rerun a calculation several times before the model is usable, and no open tool reports a clear trust score for each crystal.

## Where to start

Begin with the atomic projections that DFT already provides, and rank candidate orbital sets by how well they fit the bands in the window. Use the disentanglement step to handle entangled bands, and test the spread of the resulting functions. Add a check that compares band energies against the original DFT output, and flag any mismatch. Start with simple crystals, such as silicon and rock-salt oxides, before moving to layered and magnetic cases.

## What counts

A tool that meets the accuracy, automation and file-format lines earns full credit. Partial credit goes to a tool that works on simple crystals but fails on harder cases, to a trust score that correctly flags bad models, and to a benchmark set with a clear split.
