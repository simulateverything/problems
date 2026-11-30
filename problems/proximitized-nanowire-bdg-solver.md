---
id: proximitized-nanowire-bdg-solver
title: A self-consistent Bogoliubov-de Gennes solver for proximitized nanowires
short: A solver that finds the superconducting state of a disordered nanowire in a magnetic field, a step needed before Majorana predictions can be trusted.
field: quantum-matter
tags:
- bogoliubov-de-gennes
- nanowire
- majorana
- self-consistency
- disorder
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Device designers could predict where Majorana phases appear in a real wire with disorder and a self-consistent pairing gap, instead of using a clean-wire guess.
target:
- metric: Induced pairing gap in a clean wire with a known self-consistent solution, against the reference value, relative error
  goal: ≤ 2%
- metric: Topological gap boundary field in a disordered 2-μm wire, averaged over 100 disorder realisations, against a converged reference code, absolute error in tesla
  goal: ≤ 0.05 T
- metric: Wall time for one self-consistent 2-μm wire solve on one 32-core CPU node
  goal: ≤ 6 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days for a disorder average on one node. Each self-consistent solve is hours.
starting_points:
- name: Kwant
  url: https://kwant-project.org
  note: An open package for tight-binding and Bogoliubov-de Gennes models, which a self-consistent solver can build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A semiconductor nanowire next to a superconductor can become a topological superconductor when a magnetic field is applied. The superconducting pairing in the wire is not a fixed number. It depends on the charge and the disorder, which change the gap self-consistently. Simple models that set the gap by hand can give the wrong phase boundary.

Solving the self-consistent equations for a disordered wire is costly. Each solve needs many disorder realisations to average out fluctuations, and the phase boundary is sensitive to the details of the disorder.

The task is to build a self-consistent Bogoliubov-de Gennes solver for a disordered wire that gives the topological gap boundary field. It must match a clean-wire reference and a converged reference on disordered wires, averaged over the held-out realisations.

## Why it matters

Device designers choosing wire geometry and disorder limits for Majorana experiments would use it on day one to find the field range where the topological phase is expected in their wire.

## The benchmark

Status: **needed**.

A clean wire with a known self-consistent gap is the reference for the pairing test. Disordered wires are compared with a converged reference code on the same inputs, with 100 held-out disorder realisations chosen by the benchmark keepers after the solver is frozen. Reference hardware is one 32-core CPU node. The harness reports the gap error, the field-boundary error and the run time.

## What exists today

Self-consistent Bogoliubov-de Gennes calculations for proximitized wires are published and used to interpret devices. Many studies use a fixed gap instead of a self-consistent one, and comparisons across groups are limited. Open solvers with documented disorder averages are not yet standard.

## Where to start

Solve the self-consistent gap for a clean wire without a field and compare with a known result. Add the magnetic field and locate the gap closing in a clean wire. Add disorder and average over realisations, checking how many realisations are needed for a stable boundary. Then run the held-out disorder set and compare with the reference code.

## What counts

Meets the target if the gap, field-boundary and time lines hold on held-out disorder realisations. Partial credit goes to a clean-wire gap within 5% and to a disorder average over 100 realisations that converges to within 0.1 T.
