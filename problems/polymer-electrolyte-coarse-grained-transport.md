---
id: polymer-electrolyte-coarse-grained-transport
title: Coarse-grained model of ion transport in polymer electrolytes
short: A simplified molecular model that captures how lithium ions move through a polymer electrolyte, at a fraction of the cost of atom-level simulation.
field: energy
tags:
- polymer-electrolyte
- coarse-graining
- ion-transport
- molecular-dynamics
- multiscale
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Polymer chemists could test chain lengths, salt loadings and additives for solid polymer batteries in hours, rather than in months.
target:
- metric: Ionic conductivity against an all-atom reference simulation on 15 held-out polymer and salt combinations
  goal: Within 30 percent of reference
- metric: Glass transition temperature against measured values on the same set
  goal: Within 10 K
- metric: Wall time for a 100,000-bead system for 1 microsecond of simulated time, one 32-core CPU node
  goal: ≤ 24 hours
compute: Mapping and fitting the model needs all-atom reference runs on a GPU node. Production simulations run on a CPU node.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Supports coarse-grained polymer models and the usual long-run tools.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU engine for all-atom reference runs against which the coarse model is checked.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Solid polymer electrolytes are flexible plastics that carry lithium salt. They are safer than liquid electrolytes, but ions move through them slowly, and the motion depends on how the chains move and how they hold the ions.

Atom-level simulation shows these effects clearly, but each polymer system takes far too long to explore. Simpler models run fast, but they can lose the chemistry that makes one polymer better than another.

The task is to build a coarse-grained model, where groups of atoms are represented by single beads, that reproduces the conductivity and the glass transition of an all-atom reference across a range of polymers and salts, and that runs fast enough to screen many systems.

## Why it matters

Teams developing solid polymer batteries use these models to choose chain length, salt concentration and additives. A fast model turns a few trial mixtures into a broad survey.

## The benchmark

Status: **needed**.

The reference is an all-atom molecular dynamics simulation of each system with a stated force field, run by the benchmark keepers. Fifteen polymer and salt combinations are held out and were not used to fit the model. Glass transition temperatures are compared with measured values from published work for the same polymers. The harness reports conductivity and glass transition error, and times the production run on the stated node.

## What exists today

Coarse-grained models of polymers are well established for melts, and some have been extended to salts. Their conductivity is usually compared with a few systems only. Models that reproduce both conductivity and glass transition across many salts are rare, and they have seen little open benchmarking.

## Where to start

Choose a polymer family and a salt, then build an all-atom reference and map it onto beads with a simple scheme. Fit the bead interactions to the structure and density, and then check conductivity against the reference. Add a salt-specific term if the ion-polymer binding is wrong. Test the model on held-out polymers before tuning anything further.

## What counts

Meets the target if all three lines pass on the held-out set. Partial results earn credit for conductivity within 30 percent on at least half the held-out systems, or for a glass transition within 10 K across the set.
