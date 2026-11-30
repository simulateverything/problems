---
id: idp-conformational-ensembles-from-saxs
title: Ensembles of disordered proteins that fit solution scattering data
short: A tool that builds a crowd of shapes for a floppy protein, matching how it scatters X-rays in solution.
field: biology
tags:
- disordered proteins
- ensembles
- saxs
- structure
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Researchers studying floppy proteins could describe them as populations of shapes, not one wrong picture, and compare those populations across mutants.
target:
- metric: Reduced chi-squared fit to measured small-angle X-ray scattering curves of held-out proteins
  goal: ≤ 2 for at least 70% of held-out proteins
- metric: Mean radius of gyration of the ensemble, against NMR-derived values for held-out proteins
  goal: within 10% on average
- metric: Wall time for a 200-residue protein with a 10,000-member ensemble, one 64-core CPU node
  goal: ≤ 2 h
compute: Generating and weighting large ensembles takes hundreds of CPU-hours per benchmark protein. A learned generator would add GPU time.
starting_points:
- name: DisProt
  url: https://disprot.org
  note: Curated database of experimentally characterised disordered regions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many proteins, or parts of proteins, have no fixed shape. They move between many forms all the time. A single structure file cannot describe them, so researchers describe them as an ensemble: a weighted set of shapes that together match the measurements.

Small-angle X-ray scattering is one of the few measurements that sees a whole protein in solution. It returns a curve that depends on the average shape. Several different ensembles can fit the same curve, so a good fit alone does not prove the ensemble is right. Generating diverse, physically sensible shapes is itself slow, and many generators produce shapes that are too compact or too stretched.

The problem asks for a tool that takes a disordered protein's sequence and a measured scattering curve, and returns an ensemble of shapes with weights. It should fit the data, stay within known chain statistics, and be reproducible. It should also report how many ensembles fit about equally well, so users know how uncertain the answer is.

## Why it matters

Structural biology groups studying signalling and regulatory proteins use these ensembles to see how a mutation changes the shape of a floppy region. On day one, a lab would fit its scattering data for a wild-type and a mutant protein and compare the two ensembles.

## The benchmark

Status: **needed**.

Reference data are published scattering curves and NMR-derived size measurements for proteins with known disordered regions, drawn from curated sources such as DisProt. Tuning uses one set of proteins, and scoring uses proteins held out from tuning. A blind set of recent measurements, held back by the benchmark keepers, gives the final score. The harness reports reduced chi-squared for each fit and compares ensemble size statistics to the NMR-derived values. Reference hardware is one 64-core CPU node.

## What exists today

Ensemble-fitting methods that reweight pools of shapes against scattering data are widely used and open. Generators based on chain statistics are fast but can miss the real spread of shapes. Learned generators are newer and promising but have been tested on limited sets. Fits are often good for the average curve, while the ensemble spread remains poorly constrained.

## Where to start

Start from a large pool of chain-statistics conformers, then reweight them against the scattering curve with a maximum-entropy penalty. Add a learned generator trained on published ensembles and compare the two pools. Use cross-validation to check the spread. Report the number of statistically equivalent ensembles, not only the best fit.

## What counts

Full credit needs the fit and size targets on the blind set, with the runtime target on one 64-core node. Partial credit goes to a tool that fits the curves within the chi-squared target but misses the size agreement.
