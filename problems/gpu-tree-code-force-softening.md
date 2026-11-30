---
id: gpu-tree-code-force-softening
title: A GPU tree code with validated force softening
short: A fast way to add up gravity from many dark matter particles, with a documented rule for blurring very close encounters so the answers stay honest.
field: cosmology
tags:
- gravity
- n-body
- tree-code
- gpu
- dark-matter
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Cosmologists could run large dark matter boxes on one GPU node and trust the structure inside halos.
target:
- metric: 99th-percentile relative force error against direct summation on 10,000 random particle sets, reference on a 64-core CPU node
  goal: ≤ 0.1%
- metric: Time per force evaluation for 10⁷ particles, one H100 GPU
  goal: ≤ 2 s
- metric: Radial density profile of a 10⁶-particle halo vs a reference code, at radii above 5 softening lengths
  goal: ≤ 1% difference
compute: A few GPU days for the test suite. Development also needs a direct-summation reference code on a CPU node.
starting_points:
- name: nbodykit
  url: https://github.com/bccp/nbodykit
  note: Python toolkit for measuring clustering statistics from particle output, useful for checking results.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Gravity in a cosmological simulation pulls on every particle from every other particle. Adding up all those pulls directly costs far too much for large boxes. A tree code groups distant particles into cells and treats each cell as one lump, which cuts the cost sharply.

The hard part is the close encounters. When two particles pass very near each other, the pull between them becomes huge and the time steps shrink. Softening replaces each point particle with a small smeared blob, which tames the pull. But the softening length also sets the smallest scale the code can trust. Choosing it badly biases the inner parts of halos.

The ask: a GPU tree code with a documented softening rule, force errors measured against direct summation, and a memory footprint that fits 10⁸ particles on one GPU.

## Why it matters

Teams building cosmological simulations use this kind of code to produce dark matter halos for every new model. On day one, a researcher would run a set of boxes with different dark energy settings and compare halo profiles across them.

## The benchmark

Status: **needed**.

Reference forces come from a direct-summation code with a fixed, high-precision sum, run on a 64-core CPU node. Test configurations are generated with a random seed chosen after the code is frozen, so the code cannot be tuned to them. The harness reports force error percentiles, timing on one H100 GPU, and halo profile differences against a published reference run with the same initial conditions.

## What exists today

Several mature production codes use tree and particle-mesh hybrids on GPUs and CPUs. They are used widely and are well tested. Their softening choices are usually set by convention rather than by a bound on error, and the errors at small scales are not always reported in one common form. Few codes publish a clear error budget that a new user can check on their own hardware. Porting a tree code to new GPU hardware still takes a lot of manual tuning.

## Where to start

Begin with a simple, well-specified tree code and write a direct-summation reference first. Measure force error as a function of distance from the softening length and of the opening angle that decides when a cell is treated as one lump. Port the tree walk to the GPU in small steps, checking the forces after each one. Then test softening rules on halos of known profile, and find the smallest softening that keeps the inner profile within the target. Record the rule in the code itself, so users can see what it assumes.

## What counts

A solution meets the target if all three accuracy lines and the timing line are met. Partial credit goes to a correct GPU tree code that meets the force error line without the timing line, or a documented softening rule that is checked against direct summation.
