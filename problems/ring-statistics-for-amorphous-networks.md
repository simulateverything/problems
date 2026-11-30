---
id: ring-statistics-for-amorphous-networks
title: Ring statistics tool for amorphous network structures
short: A tool that counts the closed rings of atoms in a disordered network, a simple measure of how a glass is connected at medium range.
field: materials
tags:
- amorphous
- ring-statistics
- network-glass
- structure-analysis
- glass
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Glass modellers could compare the structure of their models with each other and with published analyses, using the same counting rules every time.
target:
- metric: Number of rings miscounted on known test networks, against exact counts from their construction
  goal: '0'
- metric: Ring size distribution on a published silica model, against values from an independent analysis code
  goal: Agreement within 2 % per ring size
- metric: Time to analyse 10⁶ atoms, one 16-core CPU node
  goal: ≤ 10 minutes
compute: A workstation is enough. The work is graph analysis on the bond network, with no physics solver.
starting_points:
- name: OVITO
  url: https://www.ovito.org
  note: An open visualisation and analysis tool for atomistic data, a reference for how ring and network analysis is usually reported.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a network glass, such as silica, atoms form a connected web of bonds. Rings of bonds close the web, and their sizes describe how the structure is organised at medium range, beyond the first neighbours. The distribution of ring sizes is a common way to compare glass models with each other and with experiments.

Counting rings is easy in principle, but the answer depends on the rules. Some codes count only the smallest rings, others count all closed paths up to a limit, and the bond cut-off changes the answer. Papers often do not state which rule they used, so results cannot be compared.

The ask is a tool that counts rings in a bonded network with clear, stated rules, returns the distribution, and matches exact counts on known test networks. It should be fast enough for million-atom models.

## Why it matters

Glass modellers and computational materials researchers would use it on day one. They would load a simulated glass, get the ring distribution with the rules written in the output, and compare it with a published model.

## The benchmark

Status: **needed**.

Reference data are small test networks built with known ring counts, and a published silica model analysed by an independent code, with the rules used recorded. The benchmark keepers hold back a held-out set of models that is not released. The harness reports the exact-count match on the test networks, the agreement on the held-out models, and the time on one 16-core CPU node.

## What exists today

Ring statistics are computed in several open analysis tools and in custom scripts used in published glass studies. The rules differ between tools, so results are not always comparable. No open tool is known to me that states a fixed rule set, is tested against exact counts, and is quick on million-atom models.

## Where to start

Build small test networks with known ring counts, such as a regular lattice and a random network with fixed bonds. Write the smallest-ring and the all-paths counts from their definitions, and check the exact answers. Then compute the distribution for one published silica model and compare with an independent code. Write the rules in the output file.

## What counts

Meeting the target needs the exact counts, the agreement on the published model and the run time together. Partial results are a tool that matches exact counts on the test networks, and a distribution that matches one independent code.
