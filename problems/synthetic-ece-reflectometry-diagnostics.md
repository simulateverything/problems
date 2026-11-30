---
id: synthetic-ece-reflectometry-diagnostics
title: Synthetic electron cyclotron emission and reflectometry
short: An open code that predicts the electron temperature and density signals from microwave diagnostics, so simulated profiles can be compared with what the instruments record.
field: plasma
tags:
- synthetic diagnostic
- electron cyclotron emission
- reflectometry
- microwave
- tokamak
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Models of electron temperature and density could be checked against the microwave signals the machine records every shot.
target:
- metric: Emission temperature vs a full radiative-transfer reference, held-out profiles
  goal: Within 3%
- metric: Reflectometer cut-off position vs the reference, held-out density profiles
  goal: Within 2 cm
- metric: Wall time for one synthetic ECE and reflectometry set, one 8-core CPU node
  goal: ≤ 5 min
compute: A radiative-transfer calculation along a few hundred frequencies and rays takes minutes on a small node. Full discharge comparisons add more time.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electron cyclotron emission measures the electron temperature from the microwave light that the plasma gives off. Reflectometry sends microwaves into the plasma and measures where they bounce back, which tells how dense the plasma is at that point. Both are routine diagnostics on many machines.

To compare a simulation with these signals, the code must follow the microwaves through the plasma, including the optical depth and the reflections. Simplified treatments can misplace the emission layer, and that shifts the inferred temperature profile.

This problem asks for an open synthetic diagnostic code for ECE and reflectometry. It must match a full radiative-transfer reference on held-out profiles, and it must produce a set of signals in minutes on a small node.

## Why it matters

Transport and profile teams compare their electron temperature and density with the microwave data on each shot. On day one, a team would run the code on a simulated discharge and check whether the predicted emission layer sits where the measured one does.

## The benchmark

Status: **needed**.

Reference data are emission temperatures and reflection positions from a full radiative-transfer calculation on public profiles and machine geometries. A held-out set of profiles is generated with a fixed seed after the code is frozen, and each one is checked against the reference on the same inputs. Measured signals from published discharges are used only as a final check.

The harness reports temperature and position error and wall time on one 8-core CPU node.

## What exists today

ECE and reflectometry forward models are used in many laboratories and some are published. They are usually built for one machine, and the full treatment of optical depth is not always shared. Honest status: the methods are well known, but an open code that covers both diagnostics and is checked on held-out profiles is not common.

## Where to start

Write the emission calculation for a simple profile with a fixed optical depth, and check the emission layer against the analytic position. Add the reflectometer cut-off with a wave solver for a simple density profile, then test both diagnostics on held-out profiles against the reference. Report the profile shapes where the emission layer moves most.

## What counts

A code that meets the temperature and position targets on held-out profiles and runs a set in five minutes on one 8-core node meets the goal. Partial credit goes to a code that meets the temperature target only.
