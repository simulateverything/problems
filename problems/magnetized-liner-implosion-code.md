---
id: magnetized-liner-implosion-code
title: Open code for magnetized liner implosions
short: An open simulation code for pulsed-power implosions, where a metal liner is squeezed by a huge electrical current while holding magnetized fuel.
field: plasma
tags:
- pulsed power
- magnetized fusion
- maglif
- magnetohydrodynamics
- implosion
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Pulsed-power fusion concepts could be screened with a shared code, so teams compare designs on the same footing.
target:
- metric: Peak liner velocity and fuel temperature vs a reference measurement set from published experiments
  goal: Within 15%
- metric: Neutron yield vs a reference multi-physics code, held-out designs
  goal: Within 30%
- metric: Wall time for one 2D implosion, one 32-core CPU node
  goal: ≤ 6 hours
compute: A two-dimensional implosion needs a fine mesh and small time steps, so one run takes hours on a CPU node. Design sweeps need a cluster.
starting_points:
- name: FLASH
  url: https://flash.rochester.edu
  note: Open multiphysics code that supports magnetohydrodynamics and can be used as a starting point for a pulsed-power model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In pulsed-power fusion, a large electrical current runs through a metal liner. The current produces a magnetic pressure that squeezes the liner inward, compressing a column of magnetized fuel inside. If the compression is fast and clean enough, the fuel heats and fusion starts.

The physics couples magnetic fields, fluid motion, heating and instabilities, and it is strongly affected by the shape of the liner. Simulations need fine detail near the fuel and must follow the current over a long time. Codes for this exist, but most are closed or hard to set up for new designs.

This problem asks for an open code that simulates magnetized liner implosions in two dimensions, matches reference experiments, and reproduces the yield of a reference multi-physics code on held-out designs, all within a few hours per run.

## Why it matters

Pulsed-power fusion groups need to compare liner and fuel designs before a machine shot. On day one, a team would run a set of liner thicknesses and fuel magnetizations overnight and choose the ones to test on the next machine.

## The benchmark

Status: **needed**.

Reference data are velocity and temperature measurements from published experiments, and yields from a reference multi-physics code on a public set of designs. A held-out set of designs is generated with a fixed seed after the code is frozen, and each one is compared with the reference code on the same inputs. Experimental data are used only for a final check.

The harness reports velocity, temperature and yield error and wall time on one 32-core CPU node.

## What exists today

Multi-physics codes used for pulsed-power fusion are accurate for the experiments they were built for, but many are closed or hard to share. Open codes exist for magnetohydrodynamic implosions, and they cover simpler geometries. Honest status: the physics is well known, but an open two-dimensional code that handles the full magnetized liner problem and matches experiments is not standard.

## Where to start

Start with a magnetohydrodynamic solver for a liner in two-dimensional geometry, and check it on a simple magnetic compression problem. Add a fuel model with heating and thermal conduction, then compare the velocity history with a published experiment. Use adaptive meshing near the fuel, and test on held-out designs against the reference code.

## What counts

A code that meets the velocity and yield targets on held-out designs and runs one 2D implosion in six hours or less on one 32-core node meets the goal. Partial credit goes to a code that matches the velocity history on published experiments but not the yield.
