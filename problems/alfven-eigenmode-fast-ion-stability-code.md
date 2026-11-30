---
id: alfven-eigenmode-fast-ion-stability-code
title: Fast code for Alfvén eigenmodes driven by fast ions
short: A tool that finds which wave modes in a fusion plasma grow from the energetic particles of heating beams, and how strongly they could push fast ions out.
field: plasma
tags:
- alfven eigenmodes
- fast ions
- energetic particles
- stability
- heating
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Beam and heating plans could be checked for fast-ion losses before the plasma is run, using a stability map that updates with the profiles.
target:
- metric: Growth rate and frequency of the most unstable Alfvén eigenmode vs a reference hybrid MHD and kinetic code, benchmark cases, relative difference
  goal: ≤ 10 %
- metric: Fast-ion loss estimate vs measured losses on held-out public discharges, relative error
  goal: ≤ 40 %
- metric: Time to map the stability of one equilibrium across a range of fast-ion densities, one 64-core CPU node
  goal: ≤ 30 min
compute: Kinetic and hybrid calculations on a cluster for the reference set. The fast tool itself is meant to run on a CPU node per equilibrium.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutral beams and radio-frequency heating create energetic ions in a fusion plasma. These fast particles can excite waves called Alfvén eigenmodes, which move with the magnetic field. The waves can carry fast ions out of the core, where they would otherwise heat the plasma, and into the wall.

The drive comes from the fast-ion distribution, which is a kinetic quantity, and the wave structure comes from the bulk plasma. Modelling both together needs a hybrid approach, and the kinetic part is the expensive one. Scans over fast-ion density and beam settings are therefore rare.

The problem asks for a fast tool that finds the unstable modes and the fast-ion loss they cause, for a given equilibrium and fast-ion population, and matches a reference code and measured losses.

## Why it matters

Heating and fast-ion physics teams use the losses to set beam and heating plans. On day one, a team could check whether a planned beam scenario risks losing fast ions to the wall, and change the plan if so.

## The benchmark

Status: **needed**.

The reference is growth rates and frequencies from an established hybrid MHD and kinetic code on a set of benchmark equilibria, plus measured fast-ion losses from public discharges. A held-out set of equilibria and beam settings is generated after the tool is frozen. The harness compares the growth rate and frequency on that set, compares losses with the measured values, and times one stability map on one 64-core node.

## What exists today

Hybrid codes that couple kinetic fast ions with MHD are established and have been compared with experiment for several Alfvén eigenmode cases. They are expensive per scenario. Reduced tools exist for quick estimates and can miss the threshold for instability. Fast tools that are checked on held-out discharges across devices are not standard.

## Where to start

Start with a simple equilibrium and a single fast-ion population, and reproduce the reference growth rate. Then add the kinetic drive with a simple distribution, and check the threshold against the reference. Test the loss estimate only after the growth rate matches. Report the equilibria where the fast tool misses the instability, and the fast-ion densities at which it does.

## What counts

A tool that meets the growth, loss and timing targets on the held-out cases meets the problem. Partial credit goes to a correct growth rate on benchmark equilibria only, or to a tool that predicts instability but gives no loss estimate.
