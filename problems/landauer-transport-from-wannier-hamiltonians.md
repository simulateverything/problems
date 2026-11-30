---
id: landauer-transport-from-wannier-hamiltonians
title: Landauer transport code for Wannier Hamiltonians
short: An open program that estimates how well a thin crystal channel conducts, starting from a model of its electrons.
field: electronics
tags:
- landauer
- wannier
- ballistic-transport
- 2d-materials
- conductance
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Channel material candidates could be ranked by ballistic conductance within a day of their band structure being computed.
target:
- metric: Ballistic conductance versus energy for 40 test channels, against a reference NEGF calculation on the same Wannier model (maximum relative error)
  goal: ≤ 1 %
- metric: Wall time for a conductance spectrum of a 5 nm channel with 10⁴ Wannier orbitals, one 16-core CPU node
  goal: ≤ 15 min
- metric: 'Pass/fail: reads the standard Wannier model file and the lead definition without edits'
  goal: Pass
compute: A few CPU hours per channel for a full energy spectrum on one node. A GPU helps but is not required, since the work is mostly small matrix operations.
starting_points:
- name: Wannier90
  url: https://github.com/wannier-developers/wannier90
  note: Produces the Wannier Hamiltonians that this code would read.
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A reference for transport on tight-binding models, useful for cross-checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a short, clean channel, electrons can cross without scattering. This is called ballistic transport. Its conductance depends on how many electron states can carry current at each energy. The Landauer formula gives this conductance from the transmission of those states, and it is cheap compared with a full quantum transport calculation.

This problem asks for an open Landauer code that reads a Wannier Hamiltonian for a channel and its two leads. It should compute the transmission at each energy, sum it into a conductance spectrum, and report the result in a standard format. It should also run a check on the lead definitions, since errors there are a common source of wrong answers.

The method is classic and well understood. The difficulty is making it robust for real Wannier models, which contain long-range hopping, many orbitals and small gaps. The code also has to avoid spurious resonances from the lead states.

## Why it matters

Materials researchers use a ballistic conductance spectrum to compare candidate channel materials and to judge how much a contact limits performance. A fast open code makes that comparison routine.

## The benchmark

Status: **needed**.

Reference spectra come from an established NEGF code applied to the same Wannier models, for 40 channels drawn from public two-dimensional and nanowire materials. Twenty channels are used during development, and twenty are generated after the code is frozen, with new widths and orientations.

The harness reports the maximum relative error in conductance over the energy range, and the wall time on one 16-core CPU node for a 5 nm channel with 10⁴ orbitals.

## What exists today

Landauer calculations are built into several quantum transport packages, and Kwant does this for tight-binding models. Packages that read Wannier models directly are fewer, and most of them are tied to a single DFT code. Ballistic conductance from a Wannier model is usually accurate, but setting up the leads and checking for spurious resonances takes time, and no open tool automates those checks.

## Where to start

Begin by reading a Wannier model and checking its real-space hopping range. Compute the lead band structure and the lead velocities, and use them to build the transmission through a simple channel. Compare with a tight-binding chain whose answer is known exactly. Then add a spectral check that flags resonances from the leads, and extend the code to longer channels, using a recursive method to keep the cost low.

## What counts

A code that meets the accuracy and runtime lines and reads the standard files earns full credit. Partial credit goes to a correct code that handles only simple leads, and to an automatic lead check that catches known failure cases.
