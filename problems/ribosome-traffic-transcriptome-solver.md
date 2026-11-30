---
id: ribosome-traffic-transcriptome-solver
title: Ribosome traffic solver for whole-transcriptome translation
short: A fast simulator that tracks where ribosomes sit along each mRNA, so protein output can be estimated from the sequence alone.
field: cells
tags:
- ribosome
- translation
- tasep
- codon
- mrna
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could rank silent mutations and codon-optimised genes by predicted protein output in minutes, before any DNA is ordered.
target:
- metric: Correlation of predicted protein output with measured protein output on held-out genes
  goal: r ≥ 0.7
- metric: Wall time to simulate every human protein-coding mRNA to steady state, one 64-core CPU node
  goal: ≤ 1 hour
- metric: Ribosome density per codon compared with ribosome profiling data on held-out genes, mean relative error
  goal: ≤ 30%
compute: One 64-core CPU node with a few gigabytes of memory covers a full run. Calibration uses public ribosome profiling and proteomics data, which is small next to sequencing archives.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a cell makes a protein, ribosomes read an mRNA one codon at a time, like cars on a single lane. If one codon is slow, a queue forms behind it and fewer ribosomes can start on the next message. Traffic models of this process, often called TASEP models after a standard physics model, capture the queueing. They explain why some synonymous mutations, which change the DNA but not the protein, can still change how much protein a cell makes.

The problem is scale. A useful tool would run the traffic model for every protein-coding mRNA in a human cell at once. Each codon's speed would depend on tRNA supply, initiation rate and mRNA structure, and ribosomes would be shared between genes. Current codes work well for one gene at a time. Running thousands of genes together is slow, and the parameters are usually fitted gene by gene.

The ask is a solver that handles a full transcriptome in about an hour on one CPU node, reproduces measured ribosome density on held-out genes, and reports protein output for any sequence edit. It should be open source and usable on a workstation for single-gene work.

## Why it matters

Synthetic biologists designing expression constructs and molecular biologists studying synonymous variants would use it on day one. They could rank codon-optimised versions by predicted output before ordering DNA. Clinical geneticists studying variants that may alter translation could use the ranking to decide which variants deserve a lab test.

## The benchmark

Status: **needed**.

Reference data come from public ribosome profiling and proteomics sets measured in human cell lines. Genes are split by chromosome: chromosomes 1 to 16 are used for calibration, and chromosomes 17 to 22 and X are held out. A blind set of newly released measurements, not seen by the code authors, is kept by the benchmark keepers. The harness reports correlation, per-codon error and wall time on one 64-core CPU node.

## What exists today

Single-gene TASEP codes and simplified translation modules inside whole-cell models are available, and several are open source. They capture queueing along one message well when the rates are known. Whole-transcriptome runs with a shared ribosome pool are slow in these tools, and predictions of protein output from sequence alone are still rough. The largest errors come from genes with unusual codon use or strong mRNA structure. The honest current state is good ranking within one gene and weak ranking across genes.

## Where to start

Begin with a single-gene TASEP solver and check it against a published ribosome profile before adding more genes. Then add a shared pool of ribosomes and free tRNA, and test whether the pool changes output for genes with similar codon use. A mean-field approximation for the queue keeps the cost low. Fit initiation rates on a small training set and freeze them before any held-out test. Run each mRNA on its own CPU core so the whole transcriptome parallelises cleanly.

## What counts

The target is met if held-out correlation is at least 0.7 and the full run finishes within an hour on one 64-core node. Partial credit goes to a single-gene solver that matches ribosome profiles within the error target, and to a shared-pool version that runs on a subset of genes.
