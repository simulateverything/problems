---
id: replica-exchange-with-fewer-replicas
title: Replica exchange with fewer replicas for the same mixing
short: A way to choose the settings of a replica exchange simulation so that fewer copies are needed for the copies to swap well.
field: biology
tags:
- replica exchange
- enhanced sampling
- mixing
- molecular dynamics
- optimisation
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Replica exchange runs for large proteins could fit on a smaller allocation, which would bring the method within reach of more groups.
target:
- metric: Number of replicas needed for a round-trip time within 20% of the reference, 15 held-out systems, vs a standard geometric spacing
  goal: ≥ 30% fewer replicas
- metric: Free energy difference error vs a long reference run, same systems
  goal: ≤ 0.5 kcal/mol
- metric: Time to set up the spacing for one system, one 8-core CPU node, from a short pilot
  goal: ≤ 30 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Pilot runs on a few GPUs per system, plus long reference runs for testing.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Supports the replicas and the modified settings needed for exchange.
- name: GROMACS
  url: https://github.com/gromacs/gromacs
  note: A widely used engine with replica exchange support, for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Replica exchange runs many copies of a system at different settings and swaps them, so that each copy can escape the states it is stuck in. The copies must overlap well for swaps to happen. Too few copies leave gaps, and too many waste compute. Most studies use a standard spacing that is easy to set up but is often wasteful.

The difficulty is that the right spacing depends on the system, and the cost of finding it can eat into the savings. A spacing that works on a short pilot may not hold for the full run, and the replica count must be chosen before the run starts.

The task is to build an open method that chooses replica settings from a short pilot, and that cuts the number of replicas needed for a given mixing rate, without making the free energy estimates worse.

## Why it matters

Groups that run replica exchange for protein folding, peptide binding or conformational studies. They use it on day one to plan a run with fewer copies for the same sampling quality.

## The benchmark

Status: **needed**.

Use fifteen systems with long reference runs, and hold out a set that was not used to design the spacing rule. Run the standard spacing and the optimised spacing at equal total compute, and compare the round-trip times and free energy estimates. Report the replica counts needed for each target mixing rate, and time the spacing choice on one CPU node.

## What exists today

Replica exchange is routine, and spacing rules based on energy overlap are widely used. Many studies still use hand-chosen or standard spacings that are not optimised. Open optimisers that reduce the replica count on held-out systems, and report the change in sampling quality, are less common.

## Where to start

Run a short pilot on each system and measure the exchange rates between neighbouring replicas. Use these to set the spacing, adding replicas where the exchange is slow. Test the rule on held-out systems against a standard spacing at equal cost. Report the free energy estimates with the replica count, so that a saving in one does not hide a loss in the other.

## What counts

Meeting all targets earns full credit. Partial credit goes to a spacing rule that meets the replica-saving target on held-out systems, even if the free energy target is missed.
