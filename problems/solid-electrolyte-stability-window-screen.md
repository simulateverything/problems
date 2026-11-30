---
id: solid-electrolyte-stability-window-screen
title: Fast screen of electrochemical stability windows for solid electrolytes
short: A method that estimates the voltage range over which a solid electrolyte stays stable without breaking down.
field: energy
tags:
- solid-electrolyte
- electrochemical-stability
- phase-diagram
- high-throughput
- dft
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Battery developers could drop unstable electrolytes from a candidate list before spending time on synthesis.
target:
- metric: Error of computed lower and upper stability limits against a reference grand-potential calculation, on 100 held-out compositions
  goal: ≤ 0.2 V (MAE)
- metric: Wall time for one composition with a 200-atom cell, one 32-core CPU node
  goal: ≤ 5 minutes
- metric: Agreement of stable and unstable labels with reference calculations on held-out compositions
  goal: ≥ 95 percent
compute: A typical screen needs the energies of the compound and its decomposition products from a public database, plus a few hours per composition on a CPU node for any missing reference calculations.
starting_points:
- name: Materials Project
  url: https://materialsproject.org
  note: Provides computed energies for many compounds and their decomposition phases.
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Includes tools for building phase diagrams and grand-potential calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A solid electrolyte must not react with the electrodes it touches. If the voltage is too high or too low, the electrolyte breaks down, and that breakdown can block lithium transport and degrade the cell. Engineers need to know the voltage window in which each candidate material is stable.

The stable window follows from a thermodynamic calculation: which decomposition products are lowest in energy at each voltage. Doing this for every candidate with careful quantum calculations is slow, and the answer depends on which products are included in the search.

The task is to build a screen that predicts the lower and upper stability limits of a solid electrolyte from its composition, using a reliable phase-diagram method and a short calculation time. The result must match a careful reference on compounds the method has not seen.

## Why it matters

Materials scientists use stability windows to decide whether a solid electrolyte can survive against a lithium metal anode or a high-voltage cathode. A quick screen removes poor candidates early.

## The benchmark

Status: **needed**.

The reference is a grand-potential phase-diagram calculation with a fixed set of decomposition products and a stated energy functional. Compositions are chosen by the benchmark keepers and held out from the method's development. Their reference energies are computed after the method is frozen, so the reference cannot be tuned. Scoring compares the lower and upper limits and the stable-or-unstable label. The harness times each composition on a 32-core CPU node.

## What exists today

Public databases already report stability windows for many compounds, computed by grand-potential phase diagrams. Those values depend on the products searched and on the functional used. Generating a new value for a new compound takes hours per composition, and few open codes automate the full search. Simple chemistry-based estimates are fast but often wrong by several tenths of a volt.

## Where to start

Write an automated search that enumerates reaction products from the element list and solves for the lowest-energy set at each voltage. Use public reference energies first, and compute only the missing ones. Compare with reference results on a few known electrolytes. Then speed up the search with pruning, and check how the results depend on the set of products.

## What counts

Meets the target if all three lines pass on the held-out compositions. Partial results earn credit for a correct ranking of stable and unstable compositions, or for a method that meets the time line while staying within 0.4 V of the reference.
