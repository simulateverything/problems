---
id: chern-number-twisted-boundary-tool
title: A Chern number calculator for interacting electrons with twisted boundaries
short: A tool that computes the Chern number of an interacting electron system from its response to twisted boundary conditions.
field: quantum-matter
tags:
- chern-number
- topological-invariant
- twisted-boundary
- interacting-electrons
- quantum-hall
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could identify the topological phase of an interacting model directly, instead of inferring it from edge states or single-particle band calculations alone.
target:
- metric: Chern number of the Haldane model in each of its phases, absolute difference from the exact integer value
  goal: '≤ 0 (pass/fail: exact integer in both phases)'
- metric: Fraction of 40 held-out interacting models where the integer Chern number matches a converged reference, one 16-core CPU node
  goal: ≥ 95%
- metric: Wall time for one Chern number on a 12×12 lattice with 16 twist angles, one 16-core CPU node
  goal: ≤ 1 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes to an hour per model on one CPU node. Exact diagonalization of the cluster is the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Chern number is a whole number that labels a two-dimensional topological phase. For non-interacting electrons it can be computed from the band structure. With strong interactions the band picture fails, and the number has to be found from the many-body state.

One way is to twist the boundary conditions and track how the ground state changes. The flux that is threaded through the system pumps charge, and the total pumped charge over a full cycle gives the Chern number. The method is exact for a given cluster, but finite-size effects can make the number look fractional for a short time.

The task is to build a tool that computes the Chern number of an interacting lattice model from twisted boundary conditions on small clusters. It must return the exact integer for the Haldane model and match a converged reference on held-out interacting models.

## Why it matters

Theorists studying interacting topological insulators would use it on day one to find which phase an interacting model is in, which is the first question before any transport or edge calculation.

## The benchmark

Status: **needed**.

The Haldane model has a known Chern number in each phase, so the tool is checked against those integers. Held-out interacting models are chosen by the benchmark keepers after the tool is frozen, and their reference Chern numbers come from a converged calculation with a second method. Reference hardware is one 16-core CPU node. The harness reports the integer agreement and the run time.

## What exists today

Twisted-boundary Chern numbers are used in many studies of interacting models with exact diagonalization and DMRG. Results can be sensitive to cluster shape and to the number of twist angles. A general open tool with documented agreement on held-out models is not standard.

## Where to start

Compute the Chern number of the Haldane model in one phase and check that it is exactly plus or minus one. Add interactions on a small cluster and track the pumped charge over the twist cycle. Test how the result depends on cluster shape and the number of twist angles. Then run the held-out models and compare.

## What counts

Meets the target if the integer agreement and time lines hold on held-out models. Partial credit goes to the correct Chern number for the Haldane model in both phases and to a stable integer across three cluster shapes for one interacting model.
