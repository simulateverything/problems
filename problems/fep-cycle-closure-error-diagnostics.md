---
id: fep-cycle-closure-error-diagnostics
title: Diagnosing where a free energy network's error bars are too small
short: A tool that checks a network of linked free energy calculations for loops that do not close, and reports which links to trust less.
field: biology
tags:
- free energy network
- cycle closure
- uncertainty
- error analysis
- molecular dynamics
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Teams could see which parts of a relative free energy map are unreliable before they spend money acting on them, and rerun only those links.
target:
- metric: Fraction of links flagged as unreliable that truly have error ≥ 1.0 kcal/mol, vs reference errors from long reruns, 15 held-out networks
  goal: ≥ 0.7 precision
- metric: Fraction of true high-error links recovered by the flags, same networks
  goal: ≥ 0.8 recall
- metric: Wall time for a 40-ligand network with its stored results, one 8-core CPU node
  goal: ≤ 2 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. Reference reruns of held-out links need a few hundred GPU-hours in total.
starting_points:
- name: OpenFE
  url: https://github.com/OpenFreeEnergy/openfe
  note: Builds relative free energy networks, where the diagnostic would read its stored results.
- name: pymbar
  url: https://github.com/choderalab/pymbar
  note: Estimators whose uncertainties feed the diagnostic.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Relative free energy calculations are often linked into a network. Each ligand pair is computed, and the results should close around every loop, so that the sum of the changes around a cycle is zero. When a loop does not close, at least one link has a large error, but the calculation rarely says which one.

The difficulty is that the stated uncertainty of each link is often too small. Sampling problems, hidden slow motions and poor overlap between windows can all hide inside a link that looks precise. Loops can detect that something is wrong, but they cannot easily say where.

The task is to build an open diagnostic that reads the results of a free energy network, flags links likely to be in error, and states how reliable each flag is, judged against long reruns of held-out links.

## Why it matters

Teams that run relative free energy networks for a set of ligands and must decide which results to trust. They use it on day one to choose which links to rerun before reporting potency or making a synthesis decision.

## The benchmark

Status: **needed**.

Use networks from published relative free energy sets, with each link's result and its stored data, and hold out networks that were not used to set the flag thresholds. Choose a set of links to rerun for a long reference result, held out from the diagnostic's development. Report precision and recall of the flags against the reruns, and time one network on one CPU node.

## What exists today

Cycle-closure checks are routine in free energy workflows, and some tools report loop errors. They usually flag problems at the level of a whole loop, and do not say which link is most likely at fault. Calibrated per-link flags, checked against long reruns, are not yet standard in open tools.

## Where to start

Compute the loop closure errors on a published network and see how they compare with the stated uncertainties. Build a per-link score from the overlap of the windows, the spread between replicas and the loop residuals. Set the threshold on a calibration network only. Test it on held-out networks, rerunning a sample of flagged and unflagged links to check the precision and recall.

## What counts

Meeting all targets earns full credit. Partial credit goes to a diagnostic that meets the precision target on held-out networks, even if the recall target is missed.
