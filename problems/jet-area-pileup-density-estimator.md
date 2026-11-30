---
id: jet-area-pileup-density-estimator
title: A fast estimate of the background energy under each jet
short: When many collisions happen at once, extra energy fills the detector, and this tool measures how much of it sits under each jet.
field: particle
tags:
- pileup
- jet area
- background
- collider
- estimator
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Jet energies in busy events could be corrected on the fly in the trigger, with an estimate of the background for every jet.
target:
- metric: Bias in the estimated background energy per unit area, against the true value in simulated events with known pileup, averaged over 10⁴ events
  goal: ≤ 1 %
- metric: Wall time per event with 300 pileup vertices, one 64-core CPU node
  goal: ≤ 1 ms
- metric: Agreement with the reference FastJet area and background method on fresh events, measured as fraction of jets within 0.5 % in corrected energy
  goal: ≥ 99 %
compute: A workstation and a set of simulated events with known pileup. An attempt is a few weeks of engineering.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At a collider, several proton collisions often happen in the same instant. The extra particles from the other collisions are called pileup. They spread energy across the detector, and that energy ends up inside the jets being measured. To correct a jet, physicists first need to know how much background energy is in the region the jet covers.

The standard method estimates the background density from the median energy of small patches of the detector, and then multiplies it by the jet area. This works well for simple cases but needs many clustering steps for each event, and it can be sensitive to very soft particles and to uneven detector response.

The task is to build a fast and accurate background density estimator that works with the jet area definition, and that is fast enough to run for every event in a trigger.

## Why it matters

Experimental physicists use these corrections on every jet in every event. On day one, a team could apply a new background estimate to their simulated events and see whether the jet energy resolution improves at high pileup.

## The benchmark

Status: **needed**.

Simulated events are generated with a known number of pileup vertices, so the true background energy under each jet is known. The estimator is tested on a fixed set generated after the code is frozen. The harness reports the bias per unit area and the agreement with the reference corrected jet energies.

Speed is measured on one 64-core CPU node for events with 300 pileup vertices.

## What exists today

The FastJet area and median-density method is the standard and is in wide use. Experiments also use variants that handle very soft particles and detector gaps. These work well at moderate pileup, and their accuracy at the highest pileup levels expected in future runs is still being studied. A faster method that keeps the bias small at high pileup is not yet established.

## Where to start

Start with the FastJet area and median-density implementation and measure its bias on simulated events with known pileup. Then try different patch sizes, weights for very soft particles, and robust statistics other than the median. Check how the estimate changes when the detector has gaps or uneven response. A useful first milestone is a method that matches the reference bias on a small sample, followed by a speed test on the high pileup events.

## What counts

A solution meets the target if its background bias is within 1 %, its timing meets the goal, and its corrected jets agree with the reference on at least 99 % of jets. Partial credit is given for a method that is accurate at moderate pileup and reported honestly at high pileup.
