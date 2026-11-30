---
id: molecular-replacement-with-ensemble-models
title: Solving crystal structures from distant homologues, with ensemble models
short: A method that solves an X-ray crystal structure by fitting an ensemble of related shapes, when no close template exists.
field: biology
tags:
- molecular replacement
- x-ray crystallography
- homologues
- phasing
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Crystallographers could solve more structures from a distant relative, without the costly heavy-atom experiments needed for new phases.
target:
- metric: Success rate of molecular replacement on held-out datasets where the template is 30 to 50% identical to the target
  goal: ≥ 70%
- metric: Final R-free of the solved model on held-out datasets, against deposited structures
  goal: ≤ 0.30
- metric: Wall time for one dataset of a 300-residue protein, one 16-core CPU node
  goal: ≤ 1 h
compute: Building the ensemble library needs a few hundred CPU-hours on public structures. Each solve takes about an hour.
starting_points:
- name: Phenix
  url: https://phenix-online.org
  note: Open crystallography suite with molecular replacement tools that use ensemble models.
- name: CCP4
  url: https://www.ccp4.ac.uk
  note: Open crystallography suite with the Phaser molecular replacement program.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most crystal structures are solved by molecular replacement, which uses a known related structure as a starting guess for the phases. When the relative is close, the guess works. When it is distant, the shapes differ in places, and the search fails. Each failure means another expensive experiment to get the phases another way.

A useful idea is to use an ensemble of models, not a single template, which covers the range of likely shapes. Making the ensemble is the hard part. Models predicted from sequence can be very different from the true fold in loops and domains, and a wrong ensemble can fail just as badly as a wrong single model.

The problem asks for a method that takes a crystal dataset and a target sequence, builds an ensemble of models from distant relatives or predicted shapes, and solves the structure by molecular replacement. It should report when the ensemble is too far from the target, so that the user knows to change the approach.

## Why it matters

Crystallography groups working on enzymes and proteins from newly sequenced organisms often have no close template. On day one, a team would run the method on a stalled dataset and see whether a solution emerges from its distant relative.

## The benchmark

Status: **needed**.

Reference solutions are deposited crystal structures in the wwPDB archive, with their datasets where public. Datasets are held out by protein family, and a blind set of recent datasets with templates of 30 to 50 per cent identity, kept back by the benchmark keepers, gives the final score. The harness reports the success rate, final R-free against the deposited model, and runtime on one 16-core CPU node.

## What exists today

Ensemble molecular replacement is supported in widely used suites, and it has solved many structures from distant templates. Success depends on the quality of the ensemble and of the data, and failures often need manual reworking of the models. Few studies compare ensemble strategies across many datasets with the same settings.

## Where to start

Build an ensemble from several distant templates and from a predicted model, and trim the variable loops. Use the open molecular replacement program with the ensemble, and rank the solutions by log-likelihood gain. Test on held-out families, and report the template identity needed for success.

## What counts

Full credit needs the success, R-free and runtime targets on the blind set. Partial credit goes to a method that meets the success target for templates above 40 per cent identity and reports the cases below that.
