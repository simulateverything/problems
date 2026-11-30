---
id: lower-hybrid-full-wave-propagation-solver
title: Full-wave lower hybrid propagation and absorption solver
short: A wave solver for lower hybrid heating and current drive that goes beyond the simple ray picture to show how the waves are absorbed in the hot core.
field: plasma
tags:
- lower hybrid
- full wave
- current drive
- absorption
- waves
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Lower hybrid current drive could be designed for high-temperature plasmas, where the ray picture is known to be unreliable.
target:
- metric: Absorbed power profile vs a reference full-wave code on the benchmark hot plasma, relative difference
  goal: ≤ 10 %
- metric: Current drive efficiency vs the reference, benchmark cases, relative difference
  goal: ≤ 15 %
- metric: Wall time for one full-wave solve at the benchmark resolution, one H100 GPU
  goal: ≤ 10 min
compute: A few thousand GPU-hours for development and validation. Reference solves come from full-wave codes on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lower hybrid waves are launched from an antenna at the plasma edge and travel inward to the core, where they are absorbed by electrons and drive current. The simple ray picture follows the waves as lines, and it works well in cool plasmas. In hot, dense plasmas the waves spread and fold, and the ray picture can give the wrong absorption.

A full-wave solver resolves the wave field across the plasma, which is needed when the waves are short compared with the plasma but the absorption is strong. The solve is large and must be coupled to the electron distribution for the current drive. Full-wave codes are slow, and many ray-tracing studies are used in their place.

The problem asks for a full-wave lower hybrid solver that gives the absorbed power and current drive in a hot plasma, and matches a reference full-wave code on benchmark cases.

## Why it matters

Current drive planners need the deposition and the current drive efficiency in hot plasmas, where the simple picture fails. On day one, a team could check whether a planned launch will drive the current it needs, and where it will be absorbed.

## The benchmark

Status: **needed**.

The reference is a set of full-wave solutions from an established code for a hot benchmark plasma, with absorbed power profiles and current drive efficiencies. A second plasma, generated after the solver is frozen, is held out. The harness compares profiles and efficiencies on that plasma, and times one full-wave solve on one H100 at the fixed resolution.

## What exists today

Ray-tracing and quasilinear codes are standard for lower hybrid current drive and match experiment well in many cases. Full-wave solvers exist in a few codes and are used for checks. Their cost limits their use in scenario planning, and the range of hot plasmas where they have been checked against measurements is small.

## Where to start

Start with a cool benchmark plasma and reproduce the reference absorption. Then move to a hotter plasma where the ray picture fails, and check the absorbed power profile. Couple to a simple electron distribution to get the current drive efficiency, and compare. Use a resolution sweep to find where the result converges. Report which regimes the ray picture gets wrong, and by how much.

## What counts

A solver that meets the absorption, efficiency and timing targets on the held-out plasma meets the problem. Partial credit goes to a solver that matches the cool benchmark only, or one that matches absorption but not the current drive efficiency.
