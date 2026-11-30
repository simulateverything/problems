---
id: hdx-ms-to-structural-ensembles
title: Turning hydrogen-deuterium exchange data into protein shape ensembles
short: A tool that turns mass spectrometry measurements of how fast a protein swaps hydrogens for heavy ones into a set of shapes.
field: biology
tags:
- hdx-ms
- mass spectrometry
- ensembles
- protein dynamics
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Labs using exchange measurements could compare protein states, such as bound and free, through shapes instead of a single number per region.
target:
- metric: Agreement between predicted and measured deuterium uptake per peptide, held-out datasets
  goal: RMSE ≤ 0.5 Da
- metric: Fraction of held-out datasets where the ensemble reproduces the measured state difference, correct sign for at least 90% of peptides
  goal: ≥ 80% of datasets
- metric: Wall time for a 300-residue protein with 5,000 ensemble members, one 16-core CPU node
  goal: ≤ 6 h
compute: Development needs a few hundred CPU-hours on public exchange datasets with reference structures. Each analysis takes hours.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Source of reference structures to test the ensembles against.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open molecular dynamics code for generating candidate shapes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hydrogen-deuterium exchange tracks how quickly the amide hydrogens of a protein swap for heavy hydrogens in water. Regions that are flexible or exposed swap fast, and buried or hydrogen-bonded regions swap slowly. The result is a map of protein dynamics measured by mass spectrometry, and it is widely used to compare states.

The measurement is indirect. Each peptide reports an average over the chain it covers, and the rate depends on local structure, solvent access and chemical conditions. Turning peptide-level uptake into shapes is underdetermined, and a single model often fits the data while hiding the mixture of states that produced it.

The problem asks for a tool that takes exchange data for two protein states and returns an ensemble of shapes for each, consistent with the measured uptake. It should report which peptides constrain the ensemble and which do not, and it should not claim more detail than the peptide coverage allows.

## Why it matters

Biophysics and drug discovery groups use exchange data to see how a ligand or a mutation changes a protein. On day one, a team would compare the ensembles of a free and a bound protein and see which region moves.

## The benchmark

Status: **needed**.

Reference data are measured deuterium uptake curves for peptides from published exchange studies, with reference structures from the PDB for some of the same proteins. Datasets are held out by protein, and a blind set of recent exchange measurements, kept back by the benchmark keepers, gives the final score. The harness reports uptake error, the rate of correct state differences, and runtime on one 16-core CPU node.

## What exists today

Several open tools fit exchange data to structures or to simple dynamics models, and some use ensembles. They are most reliable for regions with dense peptide coverage, and many present one model rather than an ensemble. Back-exchange and ionisation effects are often corrected by hand, which limits reproducibility.

## Where to start

Generate candidate shapes with a short molecular dynamics protocol, and reweight them against the measured uptake per peptide. Model back-exchange with a published correction. Report the peptides that drive each reweighting, and flag regions with low coverage. Test the state difference on held-out proteins before adding more datasets.

## What counts

Full credit needs the uptake, state difference and runtime targets on the blind set. Partial credit goes to a tool that meets the uptake target on well-covered peptides and reports where the coverage is too thin to decide.
