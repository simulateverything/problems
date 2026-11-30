---
id: chiplet-thermal-resistance-network-model
title: Open thermal resistance network for chiplet packages
short: A fast, transparent model that treats each layer of a chiplet package as a simple resistance, for early design estimates.
field: electronics
tags:
- chiplet
- thermal resistance
- package
- early design
- compact model
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Early-stage package planners could get a usable temperature estimate in seconds, before any detailed meshing.
target:
- metric: Peak die temperature rise on held-out package stacks, error vs finite-element reference
  goal: ≤ 10 %
- metric: Fraction of 50 held-out package stacks that run with no manual edits
  goal: ≥ 90 %
- metric: Time per estimate, one laptop CPU
  goal: ≤ 0.1 s
compute: A laptop for the estimates. Checking against finite-element references needs one CPU node.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: Open finite-element framework for generating the reference temperatures.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chiplet package places several small dies on one base, with lids, spreaders and underfill between them. Early in a design, engineers need a quick estimate of how hot each die will run, before the layout is fixed. A detailed model is slow to set up and run for that purpose.

A thermal resistance network replaces each layer with a resistance and each heat path with a branch. It is a classic method, quick to run and easy to read. Its weakness is the sideways spreading of heat, which needs care for dies placed close together.

The task is an open, documented resistance-network tool. It builds from a package description and reports die temperatures within a stated error against finite-element references.

## Why it matters

Package and system designers use early estimates to pick materials and cooling before detailed design. On day one a team could test dozens of stack-ups and drop the ones that cannot meet their temperature limit.

## The benchmark

Status: **needed**.

Reference temperatures come from finite-element solutions of the same package stacks, using a well-tested open code. Fifty held-out package stacks, fixed before the tool is frozen, test generalisation. Timing is measured on one laptop CPU. Report how many stacks ran with no manual edits, and the error on each.

## What exists today

Thermal resistance networks are standard in packaging and appear in many tools, most of them closed. Open versions exist for simple cases. They are fast but miss sideways heat flow in dense layouts. The method is mature; an open, documented tool that is checked across many stack-ups is the gap.

## Where to start

Build the network for a single-die stack and check it against an analytic one-dimensional result. Add lateral branches for two dies and compare with finite elements. Write a parser for a simple package description. Test on ten stacks before using the held-out set. Document each resistance formula with its source. Keep the reference runs in the release.

## What counts

A solution meets the target when held-out errors and coverage hold and each estimate fits the time limit. Partial credit for correct one-die results and for a working two-die lateral model.
