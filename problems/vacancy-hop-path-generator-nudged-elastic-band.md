---
id: vacancy-hop-path-generator-nudged-elastic-band
title: Automatic migration path generation for vacancy hops in crystals
short: A tool that finds every symmetry-distinct hop a vacancy or atom can make in a crystal and computes the energy path for each.
field: materials
tags:
- vacancy
- migration-barriers
- nudged-elastic-band
- diffusion
- crystals
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: A new crystal's diffusion pathways could be listed in an afternoon, so a researcher would not miss a fast route by hand.
target:
- metric: Share of symmetry-distinct hops found for 30 test crystals, against the hop lists from expert studies in the literature
  goal: ≥ 95 %
- metric: Migration barrier difference from published DFT nudged-elastic-band values for 30 hops, mean absolute
  goal: ≤ 0.05 eV
- metric: Wall time to generate and relax all paths for one 8-atom-cell hop set with a machine-learned potential, one H100 GPU
  goal: ≤ 1 h
compute: A few hundred path calculations per crystal. With a cheap energy model, this is GPU time of minutes to an hour per structure. DFT checks on a subset add CPU time.
starting_points:
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Includes a nudged elastic band implementation for computing migration paths.
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Helps find symmetry-distinct sites and build supercells for the hop analysis.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Atoms in a crystal move by hopping into empty neighbouring sites, often through a vacancy. The rate depends on the energy barrier along each hop, and the fastest path is often not the obvious one. A researcher who lists paths by hand can miss some, especially in crystals with low symmetry. Computing each barrier with the nudged elastic band method is standard, but the setup is slow.

This problem asks for a tool that takes a crystal structure and a chosen atom type, finds all symmetry-distinct hops for an atom or a vacancy, builds the starting and ending states, and computes the barrier for each with a chosen energy model. It should reproduce published barriers for known crystals.

The main difficulty is completeness. Missing one hop can change the predicted diffusion for the whole crystal.

## Why it matters

Battery and solid-electrolyte researchers need the list of pathways to know which hops control transport. On day one they would run the tool on a new candidate structure and use the lowest barriers to decide which hops to study further.

## The benchmark

Status: **needed**.

Symmetry-distinct hop lists for 30 test crystals are taken from published expert studies, and migration barriers from published DFT nudged-elastic-band calculations serve as the reference. The energy model and relaxation settings are fixed in advance. A held-out set of 10 crystals is kept by the benchmark keepers and revealed after the tool is frozen. Reference hardware is one H100 GPU.

## What exists today

The nudged elastic band method is implemented in ASE and in many DFT codes, and migration path tools exist for some battery materials. Coverage of all distinct hops, and tests on a fixed set of crystals with published barriers, are not reported consistently. A general tool with a completeness check is not yet a standard.

## Where to start

Begin with a simple cubic crystal and a single vacancy, and list its hops by symmetry. Compute the barriers with ASE's nudged elastic band, and compare with a published value. Add hexagonal and low-symmetry crystals, and check the hop list against a manual count. Then automate the path setup for all hops, and store the results with the structure they belong to.

## What counts

A solution meets the target if the hop list is complete for at least 95 % of the held-out crystals and the barrier goal holds, within the time limit. Partial credit goes to a tool that finds the full hop list for cubic and hexagonal crystals and matches their published barriers.
