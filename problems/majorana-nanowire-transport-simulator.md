---
id: majorana-nanowire-transport-simulator
title: A transport simulator for Majorana nanowire devices
short: A quantum transport code that predicts the conductance of superconductor-semiconductor nanowires, the device used to search for Majorana modes.
field: quantum-matter
tags:
- majorana
- nanowire
- quantum-transport
- topological-superconductor
- conductance
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Experimental groups could check whether a measured zero-bias peak matches a Majorana signature or a trivial explanation before writing a paper about it.
target:
- metric: Zero-bias conductance plateau height in a clean single-channel wire, against the analytic value for a topological phase, relative error
  goal: ≤ 2%
- metric: Conductance on a 4-μm wire with 50 disorder realisations, one 16-core CPU node, against a converged reference code on the same inputs, relative error
  goal: ≤ 5%
- metric: Wall time for one 50-realisation conductance sweep on a 4-μm wire, one 16-core CPU node
  goal: ≤ 2 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes to hours on a laptop or one CPU node. Disorder averages are the main cost.
starting_points:
- name: Kwant
  url: https://kwant-project.org
  note: An open Python package for quantum transport on tight-binding models, with examples for Majorana devices.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Majorana mode is a special kind of zero-energy excitation that can appear at the ends of a semiconductor nanowire next to a superconductor. Such modes are a candidate building block for topological quantum devices. Many experiments report a zero-bias peak in conductance, and a peak alone does not prove that a Majorana mode is present.

Trivial states, such as disorder-induced low-energy states, can produce peaks that look similar. Distinguishing them needs the full conductance pattern as a function of field and gate voltage, averaged over disorder.

The task is to build a transport simulator for superconductor-semiconductor wires that gives conductance maps and disorder averages. It should reproduce the analytic plateau for a clean topological wire and match a reference code on disordered wires.

## Why it matters

Experimental groups building Majorana devices would use it on day one to test whether a measured conductance pattern is consistent with a topological phase, or with a disorder explanation.

## The benchmark

Status: **needed**.

The clean-wire plateau has an analytic value for a topological phase. Disordered wires are compared against a converged reference transport code on the same inputs, with the disorder realisations and parameters chosen by the benchmark keepers after the simulator is frozen. Reference hardware is one 16-core CPU node. The harness reports the plateau error, the conductance error against the reference and the run time.

## What exists today

Several open and in-house codes simulate Majorana transport in tight-binding models, and their conventions are broadly consistent. Comparisons across groups are limited, and disorder averages often use few realisations. A documented open simulator with a shared benchmark is not yet standard.

## Where to start

Build a single-channel Kitaev-style wire in a tight-binding model, and check the zero-bias conductance plateau in the topological phase. Add a lead and the Zeeman field, and map the conductance against field. Add disorder and average over realisations, and compare with the reference code on the held-out inputs.

## What counts

Meets the target if the plateau, reference-agreement and time lines hold on held-out inputs. Partial credit goes to the clean-wire plateau within 5% and to a disorder average that matches the reference within 10%.
