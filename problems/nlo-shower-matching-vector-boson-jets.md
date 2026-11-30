---
id: nlo-shower-matching-vector-boson-jets
title: NLO matching with parton showers for vector boson plus jet production
short: A matching method that combines next-to-leading-order predictions for W and Z bosons with jets with a parton shower, without double counting.
field: particle
tags:
- shower-matching
- nlo
- vector-bosons
- jets
- event-generation
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Precision predictions for W and Z plus jets would be available in the same showered events that detector studies use.
target:
- metric: Inclusive Z-boson and jet transverse momentum spectra from the matched sample against a fixed-order NLO calculation at the same scales, relative difference in the bulk
  goal: ≤ 3%
- metric: Jet transverse momentum spectra against measured distributions at the same energy, χ² per bin across 20 bins, using 10⁷ events
  goal: ≤ 1.2× reference generator
- metric: Wall time to produce 10⁷ matched events, one 64-core CPU node
  goal: ≤ 48 h
compute: Generating the NLO input and the showered events for validation. Production samples need a large cluster.
starting_points:
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: NLO calculator and matching framework for this process class.
- name: Pythia
  url: https://pythia.org
  note: Shower used for the matched samples in standard comparisons.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A parton shower gets the soft and collinear emissions right but is less accurate for hard, widely separated jets. A fixed-order next-to-leading-order calculation gets the hard emissions right, but it gives no showered events. Matching combines the two: the NLO correction is kept for the hard emissions, and the shower fills in the rest, with a subtraction that avoids counting the same emission twice.

For vector boson plus jet production, the matching must cover several jet multiplicities, and the choice of scales and the handling of the highest multiplicity affect the result in the tails. Groups differ in how they combine the samples, and the spread shows up in the transverse momentum spectra.

The ask is a matched sample for Z plus jets that agrees with the NLO calculation in the bulk, agrees with measured jet spectra within the reference's χ², and is produced at the stated cost.

## Why it matters

Z plus jets and W plus jets are the main backgrounds in many searches and the reference processes for precision measurements of the W mass. Better matched samples reduce the systematic uncertainties in these analyses.

## The benchmark

Status: **needed**.

The reference is a fixed-order NLO calculation at the stated scales, and measured jet transverse momentum spectra from a public collider measurement at the same energy. The held-out part is a set of spectra measured after the matching is frozen, or a different jet multiplicity not used in tuning. The harness compares the matched spectra with the NLO calculation and the data, and records the wall time on a 64-core CPU node.

## What exists today

MC@NLO and POWHEG-type matching, with multi-jet merging, are standard for vector boson plus jets, and their predictions are used widely. Agreement with data is good in most of the range, with known differences in the tails of the transverse momentum. Merged samples with NLO accuracy for several jet multiplicities exist, but their setup is complex and needs careful checks.

## Where to start

Generate the NLO Z plus one jet sample at the stated scales and compare with the fixed-order result. Match it to a shower, and check the transverse momentum spectrum of the Z boson. Add the zero-jet and two-jet samples with a merging rule, and check for double counting. Compare the jet spectra with the measured data at each step.

## What counts

The matched sample meets the target when the bulk agrees with the NLO calculation and the jet spectra meet the χ² limit at the stated cost. Partial credit goes to a correct NLO-plus-shower sample for one jet multiplicity, and to a documented merging check that shows no double counting.
