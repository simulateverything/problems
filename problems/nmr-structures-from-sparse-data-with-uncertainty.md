---
id: nmr-structures-from-sparse-data-with-uncertainty
title: NMR structures from sparse data, with honest uncertainty
short: A structure calculation for NMR data that gives a set of models, and says which parts of the protein the data leave open.
field: biology
tags:
- nmr
- structure calculation
- uncertainty
- sparse data
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: NMR labs could report which regions of a protein are truly defined and which are not, which protects against over-reading a single model.
target:
- metric: Backbone RMSD of the ensemble to a reference structure solved by another method, held-out proteins
  goal: ≤ 2.0 Å for well-defined regions
- metric: Fraction of residues where the reported uncertainty contains the reference position, held-out proteins
  goal: ≥ 90%
- metric: Wall time for a 150-residue protein with 3,000 restraints, one 8-core CPU node
  goal: ≤ 1 h
compute: Validating the method needs a few hundred CPU-hours on public NMR datasets. Each structure then takes about an hour.
starting_points:
- name: BMRB
  url: https://bmrb.io
  note: Public archive of NMR data, including the restraint sets used in structure calculations.
- name: wwPDB
  url: https://www.wwpdb.org
  note: Archive of deposited NMR structures for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

NMR gives distances between nearby atoms and angles along the chain, but only a sparse set of them. From those numbers, a structure calculation builds an ensemble of models that all satisfy the data. The ensemble is a picture of what the data allow, and its spread is as important as its average.

In practice the spread is often read as flexibility, and the sparse data can be consistent with more than one fold. Calculations that use too few restraints give a loose ensemble, and those that use too many can force the models into a shape that the data do not require. Choosing how many models to report, and which restraints to trust, is largely a matter of habit.

The problem asks for a structure calculation that takes NMR restraints and returns an ensemble, together with a per-residue uncertainty that reflects what the data allow. It should flag restraints that conflict, and it should avoid forcing a fold where the data are silent.

## Why it matters

NMR groups studying proteins with flexible regions and drug binding sites need to know which parts of an ensemble to believe. On day one, a team would run its restraints and see which loops are defined well enough to design a mutation against.

## The benchmark

Status: **needed**.

Reference structures come from proteins solved by another method, such as X-ray crystallography or cryo-EM, deposited in the wwPDB archive, with the NMR restraint sets from the BMRB. Proteins are held out by fold, and a blind set of recent NMR data sets, kept back by the benchmark keepers, gives the final score. The harness reports ensemble RMSD, uncertainty coverage, and runtime on one 8-core CPU node.

## What exists today

Standard NMR structure calculation programs are open and widely used. Their ensembles are often over-tight or over-loose, depending on the restraint set, and uncertainty is usually reported as ensemble spread rather than as a calibrated interval. Few studies test the reported uncertainty against a structure solved independently.

## Where to start

Run an ensemble calculation with a restraint-scaling step, and compare restraint sets with and without the weakest restraints. Estimate the per-residue uncertainty from the spread of the accepted models, then calibrate it on held-out proteins. Flag restraint conflicts, and report the number of models that fit equally well.

## What counts

Full credit needs the RMSD, coverage and runtime targets on the blind set. Partial credit goes to a method that meets the RMSD target on well-defined regions and reports calibrated uncertainty that fails on the flagged regions.
