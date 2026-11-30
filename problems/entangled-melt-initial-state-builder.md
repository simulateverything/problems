---
id: entangled-melt-initial-state-builder
title: Fast builder for equilibrated, entangled polymer melt starting states
short: A tool that packs long, tangled polymer chains into a box and relaxes them, so simulations start from realistic molten plastic.
field: soft-matter
tags:
- polymer melt
- initial configuration
- entanglement
- molecular dynamics
- packing
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Any polymer simulation, from a new plastic to a new nylon blend, could start from a well-relaxed melt in minutes instead of days of hand-tuned equilibration.
target:
- metric: Entanglement length (number of monomers per entanglement) from the primitive path analysis, against the value from a long reference run, for polyethylene-like chains
  goal: ≤ 5 % difference
- metric: Density and radius of gyration after relaxation, against a long reference equilibrium run
  goal: ≤ 1 % difference
- metric: Wall time to produce a 100-chain melt of 200 beads per chain, one 64-core CPU node
  goal: ≤ 15 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: One CPU node for a few minutes per melt. Validation against reference runs needs several CPU-days on a cluster, since entanglement analysis needs long trajectories.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Standard engine for running and checking the relaxed melts.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A polymer melt is a plastic before it sets. Its chains are very long, so they tangle like cooked spaghetti and move slowly. A simulation of such a melt must start from a state where the chains are already packed and mixed. Random starting positions overlap and freeze the wrong structure into the run.

Getting a good start is slow. The usual method is to compress and heat the system step by step, then cool it back down, often over many hours. Tangles that form in this process depend on the procedure, so two users can get different melts from the same chemistry.

The task is a builder that makes equilibrated melts quickly. It should place chains with no overlaps, relax the system to the right density, and produce tangles with the right entanglement length. Its output has to match long reference runs, not just look packed.

## Why it matters

Polymer engineers and computational chemists need a reliable melt before they can measure viscosity or chain stretching. On day one, a builder that gives the correct entanglement state lets them start a new polymer study without first spending a week on equilibration.

## The benchmark

Status: **needed**.

Reference melts come from long, slow equilibration runs in LAMMPS of the same chemistry, which can be regenerated from public force fields. The held-out part is a set of chain lengths and densities that the developers do not test during tuning. The harness measures the entanglement length by primitive path analysis, the density and chain size after relaxation, and the wall time on one 64-core CPU node.

## What exists today

Standard practice builds melts with a packing tool and then runs slow compression cycles in LAMMPS or GROMACS. These work, but the cost is high and the outcome depends on the user. Some tools automate the steps for common polymers. None is a validated, general builder that is checked on entanglement, not just density.

## Where to start

Start with a single chain family, such as a bead-spring model or a simple polyethylene model. Measure the entanglement length from a long reference run first, so you know the target. Build an initial packing with no overlaps, then relax it with a soft-to-hard potential ramp and short, cheap moves. Compare entanglement length and chain size as you go. Once one family passes, extend to other chain lengths and densities.

## What counts

A builder meets the target if it passes the entanglement, density and wall-time lines together. Partial credit goes to a builder that hits density and chain size but misses entanglement, since that is the harder check.
