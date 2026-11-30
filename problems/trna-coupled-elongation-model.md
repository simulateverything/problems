---
id: trna-coupled-elongation-model
title: tRNA-coupled translation elongation model for codon usage
short: A model in which the supply of charged tRNA molecules sets how fast ribosomes read each codon, linking codon choice to protein output.
field: cells
tags:
- trna
- codon-usage
- elongation
- translation
- ribosome
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Protein engineers could predict how a codon change alters output when tRNA supply shifts, for example during stress or in a different cell type.
target:
- metric: Correlation of predicted and measured elongation rates across codons on held-out cell conditions, from ribosome profiling
  goal: r ≥ 0.75
- metric: Wall time for a 10,000-gene run with tRNA charging dynamics, one 64-core CPU node
  goal: ≤ 2 hours
- metric: Predicted protein output change under amino acid starvation, compared with a measured change on held-out genes, mean absolute error in log₂ units
  goal: ≤ 0.4
compute: A 64-core CPU node for simulation, and a few CPU-days for fitting. Public ribosome profiling and tRNA sequencing data are used.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ribosomes need charged tRNA molecules to add each amino acid, and the pool of charged tRNA changes with the cell's state. Codons that match rare tRNAs slow the ribosome, while common codons run fast. When amino acids run short, the pool shifts, and the codons that suffer most change with it. Codon choice is therefore not a fixed property of a gene, but depends on the conditions the cell is in.

Models of elongation usually fix the codon rates in advance. That is simple, but it misses the feedback between charging, demand and stress. Charging is itself a dynamic process involving many enzymes, and fitting the rates to ribosome profiling data is slow.

The ask is a model that couples tRNA charging to ribosome elongation, predicts codon-level elongation rates on held-out conditions, and reproduces the protein output change under amino acid starvation. It should run a 10,000-gene simulation within two hours on a CPU node.

## Why it matters

Protein engineers optimising codons for expression under changing conditions would use it on day one. Stress biologists studying how cells reallocate translation during starvation would use it to test hypotheses about which proteins are favoured.

## The benchmark

Status: **needed**.

Reference data come from public ribosome profiling and tRNA sequencing of human or yeast cells under several stress conditions. Conditions are split so that the held-out set includes one starvation condition not used for fitting. A blind condition, measured in a later study after the model is frozen, is kept by the benchmark keepers. The harness reports codon-rate correlation, starvation error and wall time on one 64-core node.

## What exists today

Elongation models with fixed codon rates are widely used and handle steady conditions well. Several models include tRNA pools at coarse level, and a few link charging to demand. These tools are rarely calibrated across many stress conditions, and their predictions under starvation are often only qualitative. The honest state is good for steady cells and rough under stress.

## Where to start

Begin with a fixed-rate elongation model on one set of codons, and check its rates against ribosome profiling. Add a charging equation for each amino acid, linked to the demand from the codons it carries, and fit its parameters on the steady conditions only. Then test the starvation prediction on the held-out condition. Keep the charging model simple enough to run inside the gene-level loop.

## What counts

The target is met if held-out codon correlation is at least 0.75, the 10,000-gene run finishes within two hours on one 64-core node, and the starvation error is at most 0.4 log₂ units. Partial credit goes to a fixed-rate model that matches steady conditions and to a charging model that improves starvation predictions.
