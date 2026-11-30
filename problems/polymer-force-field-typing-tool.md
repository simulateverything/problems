---
id: polymer-force-field-typing-tool
title: Automatic force-field typing tool for new polymer chemistries
short: A tool that reads a polymer's chemical structure and assigns the force-field parameters an atomistic simulation needs.
field: soft-matter
tags:
- force field
- polymer
- parameterisation
- atomistic
- chemistry
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could simulate a new polymer on the day it is drawn, instead of waiting months for a hand-built force field.
target:
- metric: Density of the polymer melt at 300 K and 1 bar, against measured densities for 20 polymers
  goal: ≤ 3 % mean absolute error
- metric: Glass transition temperature from a cooling run, against measured values for 20 polymers
  goal: ≤ 15 K mean absolute error
- metric: Time to assign parameters to a new polymer of 100 heavy atoms, one 64-core CPU node
  goal: ≤ 5 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Each validation polymer needs a melt run of a few GPU-hours. Parameter assignment itself is fast on a CPU node.
starting_points:
- name: GROMACS
  url: https://www.gromacs.org
  note: Runs the melt and cooling validation for each assigned polymer.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: A GPU engine that can run the same validation checks quickly.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A force field is the set of rules that tells an atomistic simulation how atoms bond, bend and attract. Every new polymer needs its own set of parameters. Today these are often built by hand, which takes months and needs an expert for each chemistry.

The typing step, which matches each atom to a rule, is the first place errors creep in. Small mistakes in the rules for side groups or end groups change density and glass transition by amounts that matter for design. Many general force fields were not tuned for polymers, so they miss these effects.

The task is a tool that takes a polymer's chemical structure and assigns a complete, consistent parameter set. It should give melts whose density and glass transition match measured values across many polymer families.

## Why it matters

Polymer chemists and materials engineers use these runs to rank new chemistries before synthesis. On day one, a typing tool lets them run a melt simulation for a monomer they have only drawn.

## The benchmark

Status: **needed**.

The reference is measured melt densities and glass transition temperatures for a set of common polymers, from public literature data. The held-out part is a set of polymers whose parameters were not used while the tool was built. The harness runs a melt and a cooling run for each held-out polymer and reports density and glass transition error, plus the assignment time on one 64-core CPU node.

## What exists today

General atomistic force fields cover many organic molecules, and several polymer-specific parameter sets are published. They fit well for common polymers. Automatic typing for new chemistries is partly covered by open toolkits. Glass transition accuracy across many polymers is often modest.

## Where to start

Begin with one polymer family, such as polyolefins, and its published parameter set as a reference. Write a typing rule set that maps each atom to a type from its neighbours. Check the assigned parameters reproduce the density of known polymers. Then extend to side-group and end-group types, and test the glass transition on a held-out set.

## What counts

A tool meets the target if it passes the density, glass transition and assignment-time lines on held-out polymers. Partial credit goes to a tool that passes density alone across the families it covers.
