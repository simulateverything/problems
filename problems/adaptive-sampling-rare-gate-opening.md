---
id: adaptive-sampling-rare-gate-opening
title: Finding a rare gate-opening in a protein within a normal compute budget
short: A way of running many short simulations that steers them toward a rare shape change, so the change is seen after a fraction of the usual compute.
field: biology
tags:
- adaptive sampling
- rare events
- protein dynamics
- gate opening
- molecular dynamics
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Rare opening and closing of gates in drug targets could be observed in a few weeks of GPU time, so that the gate's role in binding can be studied.
target:
- metric: Time to first observed opening of the gate in 10 held-out proteins with known slow opening, same total compute as a plain-MD baseline
  goal: ≥ 10× faster than the baseline, median
- metric: Agreement of the observed open-state structure with the experimental open state, 10 held-out proteins
  goal: backbone RMSD ≤ 2 Å on the gate residues
- metric: Total compute to observe the opening, one H100 GPU per trajectory, 64 GPUs in total
  goal: ≤ 1,000 GPU-hours per protein
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few thousand GPU-hours per protein for the test set. Development on a single node.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for many short trajectories.
- name: MDAnalysis
  url: https://github.com/MDAnalysis/mdanalysis
  note: Trajectory analysis for measuring gate geometry.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A protein gate may open once in a microsecond, or once in a millisecond, and a plain simulation would need a very long run to catch it. Adaptive sampling runs many short simulations, looks at where they go, and starts new ones from the most promising places. This makes better use of compute than one long run.

The risk is steering the search the wrong way. A choice of progress measure that does not reflect the gate's motion can waste the budget on uninteresting states. The method must also reach the open state at its true geometry, and not a nearby shape that looks similar.

The task is to build an open adaptive sampling method that observes a rare gate opening in held-out proteins, with a compute budget that is far below a plain simulation.

## Why it matters

Structural and computational biologists working on channels, transporters or enzymes with gated pockets. They use it on day one to see how a gate opens, which tells them where a drug might bind or block.

## The benchmark

Status: **needed**.

Use proteins with a known slow gate opening and an experimental open-state structure, and hold out ten that were not used in development. Run the method and a plain-MD baseline with the same total GPU-hours, and record the time to first observed opening. Compare the open-state structure against experiment on the gate residues. Report results per protein, with the GPU model and count.

## What exists today

Adaptive sampling methods have been used to find rare protein states, and they reduce compute compared with plain simulation. Their results depend strongly on the progress measure, and a poor choice can miss the gate. Open, documented methods with reported speed-ups on held-out proteins, and with the open-state geometry checked, are fewer.

## Where to start

Pick two or three gate proteins with known open states, and test simple progress measures based on the gate residue distances. Run many short trajectories, cluster the endpoints, and seed new runs from under-explored clusters. Compare with the plain baseline at equal GPU-hours on each protein. Check the open-state geometry once a trajectory reaches the gate, and drop runs that open to the wrong shape.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the speed target on held-out proteins with a simple gate, even if the geometry target is missed.
