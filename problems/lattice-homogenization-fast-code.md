---
id: lattice-homogenization-fast-code
title: A fast lattice physics code for homogenizing fuel assemblies
short: A tool that reduces a detailed fuel assembly to a simple set of averaged neutron properties, so that full-core calculations can use them.
field: nuclear
tags:
- lattice-physics
- homogenization
- neutronics
- fuel-assembly
- cross-sections
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Core designers could generate few-group data for new assembly designs in minutes, and test many designs before a full-core run.
target:
- metric: Assembly multiplication factor vs a reference detailed transport calculation on 20 fresh assembly designs, mean absolute error (pcm)
  goal: ≤ 150 pcm
- metric: Few-group cross sections vs the reference, mean relative error in the absorption cross section
  goal: ≤ 1 %
- metric: Wall time to generate few-group data for one assembly design, one 8-core laptop CPU
  goal: ≤ 5 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A transport calculation of one assembly with reflecting boundaries, repeated over a set of conditions. Minutes on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A full reactor core is far too large to model pin by pin in every design study. Lattice physics codes solve one fuel assembly in detail, then average its neutron properties into a few energy groups. The full core model then uses these averaged properties, which is called homogenisation. The averaging must account for the neutron spectrum in the assembly, and for how it changes with burnup and coolant conditions. Current tables are often produced by hand or with fixed rules. The ask is an open code that generates these few-group properties for any assembly design, checks them against a detailed reference on fresh designs, and runs fast enough for design loops.

## Why it matters

Core designers need few-group data for each assembly design before a full-core analysis. On day one, a designer generates the data for a new assembly and checks the multiplication factor against the reference.

## The benchmark

Status: **needed**.

Reference values come from detailed transport calculations of assembly designs, using a reference code. Twenty fresh assembly designs form a blind, held-out set kept by benchmark keepers, and the author does not see their reference results. The harness compares the assembly multiplication factor and few-group cross sections on that set, and times one design on an 8-core laptop CPU.

## What exists today

Lattice physics codes are widely used in the nuclear industry and in research, and they produce few-group data for most reactor types. Their results are accurate within the design ranges they were built for. Open codes with a clear accuracy statement on new designs are fewer.

## Where to start

Compute the multiplication factor for a single pin cell with reflecting sides, and check against a reference. Extend to a full assembly, and generate the few-group cross sections with a simple energy condensation. Test on five fresh designs, then the blind set.

## What counts

Meeting the target means passing all four lines on the blind designs. Partial credit goes to a code that gives the assembly multiplication factor within 300 pcm on a pin cell and assembly set, with few-group data for one reactor type.
