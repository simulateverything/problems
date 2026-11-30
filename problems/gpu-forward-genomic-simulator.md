---
id: gpu-forward-genomic-simulator
title: GPU forward simulator of genomes for large populations
short: A fast simulator that follows the genetic history of a large population over many generations, checked against an established tool.
field: populations
tags:
- population-genetics
- genomics
- gpu
- simulation
- evolution
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could test how well a genetic inference method works on a realistic population in hours, instead of queuing the job on a shared cluster for days.
target:
- metric: 'Agreement with SLiM on the same models (selection, migration and demography) and fixed summary statistics: mean relative difference in nucleotide diversity and linkage disequilibrium'
  goal: ≤ 1%
- metric: Wall time for 10,000 diploid individuals over 10,000 generations with a 10 Mb genome, one H100 GPU
  goal: ≤ 1 h
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: One GPU for development and benchmark runs, and a multi-core CPU node to run the reference simulator on the same test models. Each benchmark run takes hours at most.
starting_points:
- name: SLiM
  url: https://github.com/MesserLab/SLiM
  note: A widely used forward-time simulator whose output is the reference for this problem.
- name: stdpopsim
  url: https://github.com/popsim-consortium/stdpopsim
  note: A library of published demographic models that makes it easy to run the same scenarios.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Population genetics asks how genes change over time, through mutation, random drift, migration and natural selection. Forward simulators model this one generation at a time, following every individual's genome. They are the most flexible tools for testing ideas, from how a gene spreads through a species to how a pathogen escapes an immune response. Their drawback is cost, since a realistic population can need millions of genomes tracked over thousands of generations.

The hard part is that the work is spread across many small steps that each touch the same data. Mutation, recombination, selection and mating must run in order, and GPU versions have to keep this order while avoiding slow memory access. Results must also match a trusted reference in the statistics that matter, or they will mislead the researchers who use them.

The problem asks for a GPU forward simulator that reproduces a trusted reference on the same models, and runs large populations much faster on one graphics card.

## Why it matters

Researchers who infer selection or demographic history from genomes use simulators to check their methods. On day one, a group would simulate a set of scenarios with known answers, run their inference pipeline on them, and see how often it recovers the right history.

## The benchmark

Status: **needed**.

The reference is SLiM, run on the same scenario files, including published demographic models from stdpopsim. The benchmark uses 12 test models covering a bottleneck, an expansion, migration and selection. Their parameter files are a held-out set, generated and kept by the benchmark keepers until the code is frozen. The harness compares nucleotide diversity, the site frequency spectrum and linkage disequilibrium, and records wall time on one H100 GPU and on a 64-core CPU node.

## What exists today

SLiM is a mature and flexible forward simulator that runs on CPUs and is widely used. Other forward simulators exist, but speed usually comes at the cost of model flexibility. The practical limit is the size of the population and genome: simulations of very large populations over long histories can run for days, so researchers often shrink the model to fit.

## Where to start

Start with a single population and neutral mutation, and match the reference's diversity statistics exactly. Then add selection, one feature at a time, and compare each against SLiM on fixed seeds. For the GPU, a useful first step is to keep the genome in compact arrays and do mating in batches. Profile memory traffic early, since it usually dominates. Write the comparison harness before the simulator, so every change is checked against the reference.

## What counts

Meeting the agreement line and the speed line together earns full credit. Partial credit goes to a version that matches the reference on neutral models but not on selection, or one that is faster than the reference but misses the agreement line.
