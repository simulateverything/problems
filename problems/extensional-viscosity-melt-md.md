---
id: extensional-viscosity-melt-md
title: Molecular dynamics of stretching polymer melts with strain hardening
short: A simulation method that stretches a molten polymer like a thread and predicts how much it resists, including the sharp rise under strain.
field: soft-matter
tags:
- extensional flow
- strain hardening
- non-equilibrium md
- polymer melt
- rheology
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Simulators could predict strain hardening for a new polymer, the property that keeps a melt from breaking during blow moulding and fibre drawing.
target:
- metric: Transient extensional viscosity against a reference bead-spring run at the same strain rate, for strains up to 4
  goal: ≤ 15 % deviation
- metric: Steady extensional viscosity for a long-chain melt, against the reference data from a published code
  goal: ≤ 20 % deviation
- metric: Wall time to reach strain 4 for a 10⁵-bead melt, one H100 GPU
  goal: ≤ 4 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A single run takes a few GPU-hours. Validation needs several strain rates and independent starting melts.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Has non-equilibrium flow tools for bead-spring melts and is a fair reference.
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU engine that can run the same flows at larger scale.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stretching a polymer melt is different from shearing it. As a thread is pulled, its chains line up, and the resistance can rise steeply. This strain hardening is what lets a melt form a stable bubble or a thin fibre. Models that only handle shear miss it entirely.

Simulating extension is hard. The melt must be stretched far enough to show the rise, but the chains tend to break up or slide in ways that differ from real melts. Setting the strain rate wrongly can change the answer by a large factor, and the stretched state is far from equilibrium.

The task is a method that simulates extensional flow of entangled melts and gives a correct transient and steady extensional viscosity. It must match a validated reference at several strain rates and reach large strains in reasonable time on one GPU.

## Why it matters

Fibre and film makers use extensional viscosity to predict whether a melt will draw without breaking. On day one, a simulation tells them which molecular changes raise the hardening, before a trial line is run.

## The benchmark

Status: **needed**.

The reference is a published set of bead-spring extensional runs at several strain rates, which can be regenerated with a public code. The held-out part is a set of strain rates and chain lengths not used while tuning the method. The harness compares transient and steady viscosities with the reference and measures wall time for strain 4 on one H100 GPU.

## What exists today

Non-equilibrium MD of extensional flow has been done for bead-spring melts in several codes. Results match experiments in trends, but quantitative agreement across strain rates and chain lengths is limited. Most published runs cover only a few strain rates, and few report wall time at large strain.

## Where to start

Reproduce a known shear run in your code first, then switch to an extensional protocol with a fixed strain rate. Check that the stress reaches a plateau at small strain rates. Increase the strain rate and check for artefacts from the box shape. Compare the hardening curve with the reference at each rate, and add longer chains last.

## What counts

A method meets the target if it passes the transient, steady and wall-time lines together. Partial credit goes to a method that matches the reference at one strain rate.
