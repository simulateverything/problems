---
id: mirror-machine-end-loss-code
title: Open code for end losses in magnetic mirror machines
short: An open simulation code that predicts how fast hot plasma escapes from the ends of a magnetic mirror, a simple alternative to a tokamak.
field: plasma
tags:
- magnetic mirror
- end losses
- alternative confinement
- kinetic
- fusion
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Mirror-based fusion concepts could be screened by a common code, so promising ones get built and weak ones are dropped early.
target:
- metric: Axial loss rate vs full Monte Carlo reference, benchmark mirror geometries
  goal: Within 10%
- metric: Wall time for one benchmark case, one 64-core CPU node
  goal: ≤ 30 min
- metric: Reads the shared input format and runs end-plug and tandem geometries, pass/fail
  goal: All benchmark geometries run
compute: A Monte Carlo reference for one mirror geometry takes hours on a CPU node. A fast code should keep one benchmark case within half an hour on the same node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A magnetic mirror holds plasma between two strong magnetic coils. Particles bouncing between the coils are trapped, but particles moving nearly along the field line escape out of the ends. How fast they escape decides how much hot plasma the machine keeps.

The loss rate depends on collisions, the shape of the magnetic field and the energy of the particles, all at once. The most accurate answers come from Monte Carlo codes that track many particles. They are reliable but slow, and they are hard to fit into a design study that needs many geometries.

This problem asks for an open code that computes the end-loss rate for a mirror geometry, accurately enough to match a Monte Carlo reference, and fast enough to screen many end-plug and tandem designs.

## Why it matters

Teams working on mirror and other open-ended fusion concepts need to compare geometries quickly. On day one, a team would run the code on a set of end-plug designs and pick the two with the lowest loss for a detailed study.

## The benchmark

Status: **needed**.

Reference data are loss rates from Monte Carlo runs on a public set of mirror geometries and plasma profiles. A held-out set of geometries is generated with a fixed seed after the code is frozen, and each is checked against a full Monte Carlo run with the same inputs. Simple cases with analytic loss rates anchor the checks.

The harness reports loss error and wall time on one 64-core CPU node.

## What exists today

Monte Carlo and kinetic codes for mirror loss exist and are accurate, but they are specialist tools and not widely shared. Simple analytic estimates work for basic geometries and fail when the field shape is complex. Honest status: accurate methods are known, but an open code that handles arbitrary end-plug and tandem geometries is not available.

## Where to start

Start from the analytic loss-cone estimates for simple mirrors, and build a Monte Carlo collision model that reproduces them. Extend to realistic field profiles, then to end-plug and tandem geometries. Use variance reduction for the rare escaping particles, and check every geometry against the analytic limit where it applies. Write the input format so it can be shared.

## What counts

A code that meets the loss-rate target on held-out geometries, runs one case in under thirty minutes on one 64-core node and reads the shared format meets the goal. Partial credit goes to a code that matches the analytic limits and the simple-mirror cases only.
