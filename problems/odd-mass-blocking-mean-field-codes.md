---
id: odd-mass-blocking-mean-field-codes
title: Blocking for odd-mass nuclei in mean-field codes
short: A method that handles the unpaired nucleon in odd-mass nuclei, so that mean-field codes give the correct energies for them.
field: nuclear
tags:
- odd-mass-nuclei
- blocking
- pairing
- mean-field
- quasiparticle
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Global mass and deformation predictions for odd-mass nuclei, which are about half of the chart, could be made with the same care as even-even nuclei.
target:
- metric: Ground-state energies of odd-mass nuclei vs. measured masses, A = 21 to 209, same functional
  goal: ≤ 0.5 MeV mean error
- metric: Wall time for one blocked odd-mass calculation, one 64-core CPU node
  goal: ≤ 15 min
- metric: 'Test: the blocked state is the lowest one for the nuclei where an exhaustive blocking check is available'
  goal: Pass
compute: A few blocked calculations per nucleus, each a few minutes on a CPU node. Needs a mean-field code with pairing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nuclei with an odd number of neutrons or protons have one unpaired nucleon. In a mean-field calculation, that nucleon must be placed in a single-particle state, and the choice of state changes the energy and the shape. Most global studies either skip odd-mass nuclei or use simple rules that are not checked. Yet odd-mass nuclei make up a large part of the chart, and many measured quantities are for them. The problem asks for a blocking method that picks the right state for the unpaired nucleon, works for deformed and spherical nuclei, and gives energies that agree with measured masses. Its choices should be checked against exhaustive blocking on a test set.

## Why it matters

Teams that predict masses and radii across the chart would use it so that odd-mass results are as reliable as even-even ones. On day one, a user runs the method on a set of odd-mass nuclei and compares the predicted masses with the measured ones.

## The benchmark

Status: **needed**.

Reference data are measured masses of odd-mass nuclei, and exhaustive blocking results for a set of nuclei where the search is complete. The benchmark fixes the functional and the test set before the freeze, and a held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports mass errors, whether the lowest state was found, and run time on one 64-core CPU node.

## What exists today

Blocking is used in many mean-field codes, and it is known to matter for the energies of odd-mass nuclei. Most global studies use simple rules or a fixed choice of state. Exhaustive blocking gives reliable results but is costly. Few open tools provide a tested method that works across the chart, and the odd-mass errors in published global tables are often not reported.

## Where to start

Choose a small set of odd-mass nuclei with known exhaustive blocking results. Implement the blocking of one quasiparticle with a simple rule, and compare with the exhaustive results. Measure the fraction of cases where the rule finds the lowest state. Add a second step that tests several candidate states near the Fermi surface, and check its cost. Then test the method on a held-out set of odd-mass nuclei and compare with measured masses.

## What counts

The target is met when the odd-mass energies agree with measured masses within 0.5 MeV on average, the blocked state is the lowest in the exhaustive-check cases, and the runs fit the time limit. Partial credit goes to a blocking rule that is correct for spherical odd-mass nuclei only.
