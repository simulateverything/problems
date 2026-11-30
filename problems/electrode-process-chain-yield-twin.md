---
id: electrode-process-chain-yield-twin
title: Digital twin of the electrode process chain from mixing to calendering
short: A linked set of simulators that follows a battery electrode from slurry mixing through drying to calendering and predicts the performance of the finished electrode.
field: energy
tags:
- digital twin
- process chain
- battery manufacturing
- multiscale
- yield
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Manufacturers could trace the effect of a change in mixing on final rate capability and yield, and tune the whole line on a computer before any production run.
target:
- metric: Predicted rate capability of the finished electrode, compared with a reference chain of coupled open codes on 50 held-out process settings; mean error
  goal: ≤ 3%
- metric: Rank correlation between predicted and reference sensitivity to each process setting, on held-out settings
  goal: ≥ 0.9
- metric: Wall time for one full chain run, from slurry to calendered electrode, one 64-core CPU node
  goal: ≤ 12 h
compute: Several CPU-years to build the linked models and reference chain, and a few GPU-months for validation. A single chain run takes most of a day on one 64-core node.
starting_points:
- name: Project Chrono
  url: https://github.com/projectchrono/chrono
  note: Open granular dynamics engine for the mixing and calendering stages.
- name: OpenPNM
  url: https://github.com/PMEAL/OpenPNM
  note: Open pore-network framework for the transport stage.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Making a battery electrode is a chain of steps. The slurry is mixed, coated, dried and calendered, and each step changes the structure that the next one inherits. The final pore structure sets how fast the battery can charge and how much energy it stores. Changes in mixing can therefore show up as a loss of rate capability after calendering, but few tools follow the structure across all of these steps.

The problem is to link simulators for mixing, drying and calendering into one chain that passes the microstructure from step to step, and predicts the rate capability and sensitivity of the finished electrode. The chain must reproduce a reference chain of coupled open codes on settings it has not seen.

A working tool would let manufacturers test process changes on a computer, and see which step limits their performance.

## Why it matters

Manufacturers of battery electrodes want to know which step drives a performance loss before they change equipment. On day one, a process team would run the chain on a proposed recipe change, see which step moves the rate capability, and target trial runs at that step.

## The benchmark

Status: **needed**.

Reference results come from a chain of open codes, one for each step, linked with a fixed documented hand-off rule and run on 50 process settings. The benchmark keepers choose these settings and do not disclose them until the chain is frozen. The harness compares rate capability and sensitivity ranking on the held-out settings and measures run time for one full chain on a 64-core CPU node.

## What exists today

Each step has open and commercial tools, and some battery design packages cover parts of the chain. Linked models that carry the full microstructure from mixing to calendering are rare in published work. The hand-off between steps is usually simplified, so errors can build up along the chain and are hard to trace.

## Where to start

Start with two linked steps, such as calendering and transport, and check their hand-off against a combined reference. Add the other steps one at a time, and record the error after each addition. Use a shared microstructure format so that each step reads and writes the same description. Keep a sensitivity table for each stage, since that is what the users need most.

## What counts

A submission meets the target if all three lines are met on the held-out settings. Partial credit goes to a chain that meets the rate capability line for the last two steps only, and to a documented hand-off format that others can reuse for new recipes.
