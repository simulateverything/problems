---
id: prompt-neutron-event-generator
title: A fast event generator for prompt fission neutrons
short: A simulation tool that samples how many neutrons a fission event releases, and their energies, for use in transport codes.
field: nuclear
tags:
- fission
- prompt-neutrons
- monte-carlo
- event-generator
- transport
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Shielding and criticality studies could use physically consistent fission neutron sources, with the right links between neutron number and fragment properties, without slow hand-made tables.
target:
- metric: Mean prompt neutron multiplicity vs measured values for 15 benchmark fissioning systems, absolute error
  goal: ≤ 0.1 neutrons
- metric: Mean prompt neutron energy vs measured spectra for the same 15 systems, absolute error
  goal: ≤ 0.1 MeV
- metric: Multiplicity distribution at fixed fragment mass vs measured distributions, reduced chi-squared
  goal: ≤ 2
- metric: Sampling rate for complete fission events, one 64-core CPU node
  goal: ≥ 10⁵ events per second
compute: Millions of sampled events on a CPU node. The physics is mostly sampling from fitted or tabulated distributions, so the cost per event is low. Optional fragment inputs come from a yield generator.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a nucleus splits, the two fragments fly apart hot and shed neutrons. Transport codes need samples of the neutron count and energies for each fission event. These samples must be linked to the fragments: heavier fragments and more excited fragments tend to emit different numbers of neutrons. Current models are often fitted to average values, or they sample without these links. The ask is an open event generator. It should sample whole events, keep the correlations between fragment mass, fragment energy and neutron number, match measured averages and spectra, and run fast enough for shielding and criticality calculations with millions of events.

## Why it matters

Criticality and shielding analysts run transport codes with millions of fission events. On day one, they pass the generator to their transport code and get a neutron source for a reactor or detector study, with the right correlations between neutrons and fragments.

## The benchmark

Status: **needed**.

Reference data are measured prompt neutron multiplicities, spectra and fragment-dependent averages from public evaluations and the EXFOR database, for thermal and fast neutron-induced fission. Benchmark keepers hold back fifteen systems and their spectra, which the author does not see. The harness compares sampled averages and distributions with those held-out values. It times a fixed event batch on one 64-core CPU node.

## What exists today

Several codes sample prompt fission neutrons from fragment-based models, and some are used in research transport work. They reproduce average multiplicity and spectrum for well-measured systems. Correlations with fragment energy are often approximate, and for many systems the event generation depends on a few fitted parameters.

## Where to start

Start from a fragment-level model that takes fragment mass, charge and excitation energy as inputs. Sample neutron emission from each fragment in its rest frame with a standard evaporation spectrum, then boost to the laboratory frame. Validate the averages against the training systems. Test the correlations by reproducing the measured multiplicity as a function of fragment mass. Use vectorised sampling and keep random-number handling reproducible.

## What counts

Meeting the target means passing all four lines on the held-out systems. Partial credit goes to an event generator that matches the multiplicity line and produces physically consistent events, even if the correlation test is not yet met.
