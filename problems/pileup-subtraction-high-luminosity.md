---
id: pileup-subtraction-high-luminosity
title: Per-particle pileup removal for high-luminosity collider runs
short: This tool removes the particles from extra collisions before jets are measured, so the energies of jets from the main collision are accurate.
field: particle
tags:
- pileup
- jet energy
- high luminosity
- collider
- reconstruction
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Experiments could keep high-quality jet measurements in future high-luminosity runs, when many more collisions will happen at once and existing methods degrade.
target:
- metric: Jet energy resolution at 50 GeV in simulated events with 200 pileup vertices, against the same events with no pileup
  goal: ≤ 15 %
- metric: Fraction of pileup particles removed, and fraction of hard-scatter particles wrongly removed, on fresh simulation
  goal: ≥ 95 % removed, ≤ 2 % wrongly removed
- metric: Wall time per event with 200 pileup vertices, one 64-core CPU node
  goal: ≤ 20 ms
compute: A cluster of CPU nodes and a large set of simulated collision events with and without pileup. An attempt is several months of work, mostly on training data and testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Pileup is the set of extra particles produced by collisions that happen in the same bunch crossing as the main one. At high luminosity, the number of such collisions per crossing rises, so the detector sees far more background. Each jet picks up energy from these extra particles, which shifts its measured energy and blurs the measurement.

Existing methods remove pileup particles one at a time, using the position and timing information available for each particle. They work well at moderate pileup. The task becomes harder when many collisions overlap, because the signal from each particle is less clean and the choice of which particles to remove affects the jet energy scale.

The task is to build a per-particle pileup removal method that keeps jet energy resolution close to the no-pileup case at very high pileup, while not removing too many particles from the main collision.

## Why it matters

Reconstruction teams at collider experiments run pileup removal on every event before jets are formed. On day one, a group could test a new method on its simulated high-pileup samples and compare the jet energy resolution against its current baseline.

## The benchmark

Status: **needed**.

The reference is a set of simulated events generated with and without pileup, using the same hard-scatter events. The harness compares corrected jet energies against the no-pileup truth, and counts how many pileup particles are correctly removed. The sample is generated after the code is frozen, so the method cannot be tuned to it.

Speed is measured on one 64-core CPU node for events with 200 pileup vertices.

## What exists today

Several experiments use per-particle pileup removal methods that weigh each particle by how likely it is to come from the main collision. These work well at the pileup levels of recent runs. Their performance at the much higher pileup of future runs has been studied, but resolution still degrades, and the trade-off between removing pileup and keeping signal is not solved for all cases.

## Where to start

Start with a simulation sample that has the same hard-scatter events with and without pileup, so you can measure the true resolution. Build a baseline from a published per-particle weighting method and find where it fails at high pileup. Then try a learned weighting model that uses position, timing and local shape of each particle, and check that it does not remove too many hard-scatter particles. Test the model on events with different pileup levels, not only the one it was trained on.

## What counts

A solution meets the target if it meets the resolution, removal and timing goals together. Partial credit is given for a method that meets the resolution goal at a lower pileup level, or that meets the removal goals but misses the resolution goal, with the results reported.
