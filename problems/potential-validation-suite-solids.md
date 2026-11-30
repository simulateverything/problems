---
id: potential-validation-suite-solids
title: Standard test suite for interatomic potentials in solids
short: A ready-to-run battery of tests that shows, in an afternoon, whether a potential for a metal or ceramic can be trusted.
field: materials
tags:
- interatomic-potentials
- validation
- benchmark
- molecular-dynamics
- solids
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Anyone who builds or downloads a potential could learn within hours which physical properties it gets wrong, before a costly study depends on it.
target:
- metric: Share of 50 known-good and known-bad test potentials that the suite classifies correctly, against reference DFT and experimental values for elastic constants, phonons and vacancy energies
  goal: ≥ 95 % correct classification
- metric: Wall time for the full suite on one 64-core CPU node, for a classical potential
  goal: ≤ 4 h
- metric: 'Pass/fail: one command and one configuration file produce a machine-readable report with plots'
  goal: Pass
compute: Mostly CPU time, a few hours on one node per potential. Reference values come from public databases and published measurements, so the first version needs no new quantum runs.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the molecular dynamics and static calculations that the tests need.
- name: Atomic Simulation Environment
  url: https://wiki.fysik.dtu.dk/ase/
  note: A Python toolkit for building crystals and driving calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An interatomic potential is a formula that gives the energy of a set of atoms from their positions. It replaces a quantum calculation, so a molecular dynamics run can handle millions of atoms instead of hundreds. Many potentials are published as a paper and a file, but few come with an honest check of what they get right. A potential can reproduce a melting point and still predict the wrong vacancy energy or the wrong stiffness.

This problem asks for a standard test suite. It should take a potential file for a metal or ceramic and run a fixed set of checks against reference values: elastic constants, phonon frequencies, surface and vacancy energies, and the stability of a short run at high temperature. It should give a clear pass or fail for each check, and one report.

The difficulty is not the physics, which is well known. It is in making the suite fair, fast and easy to run across many potential file formats.

## Why it matters

Developers who publish new potentials, and researchers who download one for a study, both need a quick and honest check before they trust it. A group screening ten candidate potentials for a new alloy would use the suite on day one to drop the failures and keep the best few for detailed work.

## The benchmark

Status: **needed**.

Reference values come from public DFT databases and from published experimental elastic constants for common metals. The suite is first checked on potentials that have already been published, including some known to fail particular tests, so its checks can be shown to separate good from bad. A set of 50 potentials, some with known faults and submitted by volunteers after the code is frozen, is kept by the benchmark keepers and scored with the same suite. Reference hardware is one 64-core CPU node.

## What exists today

Several libraries, including ASE and phonon codes, provide pieces of these checks, and many groups keep their own scripts. No single, widely adopted suite covers elastic, phonon, defect and stability tests for both classical and machine-learned potentials. Results from two papers are therefore often hard to compare, because each used a different set of checks.

## Where to start

Begin with three potentials for one metal, one of them known to be poor. Write each test as a small function that takes a potential and returns a number and a threshold. Build the crystals with ASE and evaluate them in LAMMPS or a Python calculator. Compare each number with a DFT or experimental reference. Add the report generator last. Confirm that the suite flags the poor potential before adding more crystals or properties.

## What counts

A solution meets the target if it classifies the held-out potentials correctly and runs within the time limit on one CPU node. Partial credit goes to a suite that covers elastic constants and phonons for metals, and to one that reads at least two potential file formats.
