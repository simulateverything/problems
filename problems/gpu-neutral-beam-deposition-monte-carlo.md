---
id: gpu-neutral-beam-deposition-monte-carlo
title: GPU Monte Carlo for neutral beam deposition and fast-ion slowing down
short: A graphics-chip version of the tool that follows fast neutral atoms as they enter a fusion plasma, ionize and slow down, which heats it and drives current.
field: plasma
tags:
- neutral beam
- monte carlo
- fast ions
- heating
- gpu
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Beam heating and current drive could be checked in every scenario plan, with the fast-ion population updated to match the profiles.
target:
- metric: Deposited power profile and fast-ion density vs NUBEAM or a similar reference on the benchmark case, relative difference
  goal: ≤ 5 %
- metric: Driven current vs the reference, benchmark case, relative difference
  goal: ≤ 5 %
- metric: Wall time for one beam deposition and slowing-down calculation, one H100 GPU
  goal: ≤ 30 s
compute: One GPU for development and timing. Reference runs come from established beam codes on a cluster or a workstation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutral beams inject fast atoms into a fusion plasma. Once ionized, they become fast ions that give their energy to the plasma electrons and ions and push the plasma current around. Where they deposit and how they slow down set the heating and the current profile, which operators and designers depend on.

Following the atoms through the plasma is a Monte Carlo problem, with ionization, charge exchange and collisions along each path. The slowing-down process then sets the fast-ion distribution, which must be followed in time, since it changes with the plasma profiles. Established codes do this, but each scenario takes time.

The problem asks for a GPU code that computes the deposition and slowing-down for a beam, and matches a reference beam code on the deposited power and driven current.

## Why it matters

Heating and current drive teams plan beam scenarios before each discharge, and fast-ion physics is needed for the transport analysis. On day one, a team could run a full beam calculation within a scenario scan and see the current drive it gives.

## The benchmark

Status: **needed**.

The reference is a deposition and slowing-down result from an established beam code for a benchmark plasma and beam, with the power profile, fast-ion density and driven current. A second plasma and beam geometry is generated after the code is frozen and held out. The harness compares the power profile, fast-ion density and current on both, and times one calculation on one H100.

## What exists today

Established beam codes handle neutral beam deposition and slowing down and are used in analysis and planning. They are well checked against experiment, and many run on workstations in minutes. GPU versions of the Monte Carlo parts exist in some codes. The main limit is the cost of many scenario calculations inside a transport loop.

## Where to start

Start with a single beam in a simple plasma and reproduce the deposition profile. Add the charge exchange and the slowing-down with the reference collision model, and check the fast-ion density. Use variance reduction to lower the noise for a given cost. Compare the driven current last, since it depends on all the earlier steps. Report the particle numbers used and the noise level.

## What counts

A code that meets the power, current and timing targets on the held-out case meets the problem. Partial credit goes to a code that matches the deposition profile only, or one that matches the reference on one beam geometry.
