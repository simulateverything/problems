---
id: cofactor-aware-structure-prediction
title: Protein shapes that hold their metal ions and cofactors
short: A structure predictor that places metal ions and small cofactor molecules in the right spots, so the predicted shape keeps the groups that make it work.
field: biology
tags:
- protein structure
- metal ions
- cofactors
- structure prediction
- ligand placement
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Predicted models of metalloproteins and cofactor-binding enzymes could be trusted for function, not only for overall fold.
target:
- metric: Metal-ion site RMSD vs experimental structures, held-out metalloproteins released after the training cutoff
  goal: ≤ 1.0 Å for at least 75% of sites
- metric: 'Cofactor placement: fraction of bound cofactors within 2 Å of experimental position, held-out complexes'
  goal: ≥ 0.7
- metric: TM-score of the protein chain vs experimental structures, same set, no regression from the base predictor
  goal: ≥ base predictor median
- metric: Wall time for one 300-residue protein with one cofactor, one H100 GPU
  goal: ≤ 10 min
compute: Fine-tuning a predictor on a curated set of complexes, a few hundred GPU-days. Inference is one GPU for a few minutes per chain.
starting_points:
- name: Boltz
  url: https://github.com/jwohlwend/boltz
  note: An open biomolecular structure model that handles ligands, and a base for cofactor work.
- name: OpenFold
  url: https://github.com/aqlaboratory/openfold
  note: An open predictor that can be fine-tuned on new data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many proteins are not just chains. They carry metal ions such as zinc or iron, and small cofactor molecules that take part in reactions. These groups often decide the function of the protein, but predictors trained mainly on chains may place them badly or leave them out.

The hard part is that metal sites are small and sensitive. A few angstroms of error can change which residues bind the metal. Cofactors are flexible and appear in many shapes, and the training data for them is thinner than for protein chains.

The task is to build an open predictor, or an add-on for an existing one, that places metal ions and cofactors correctly in the predicted protein, without losing accuracy on the chain itself.

## Why it matters

Enzymologists and drug designers who work on metalloenzymes and cofactor-dependent proteins. They use it on day one to see where a metal or cofactor sits in a model, and to decide which residues to mutate or which pockets to target.

## The benchmark

Status: **needed**.

Build a test set from experimentally solved complexes with metal ions and cofactors, released after the training cutoff of the base predictor, and split by protein family. Compare the placed ions and cofactors against experimental positions after superposition on the protein chain. Report site and cofactor accuracy and the chain TM-score against the base predictor on the same set, with timing on one H100.

## What exists today

General biomolecular predictors can place some ligands and metal ions, and they perform well on common cases. Their accuracy on metalloproteins with unusual ligands is lower, and the chain accuracy sometimes drops when they try to place a cofactor. Specialised metal-site tools exist for specific sites, but an open model that covers many metals and cofactors in a single run is less common.

## Where to start

Measure the base predictor on a held-out set of metalloproteins first, and record where the metal sites fail. Add a fine-tuning step with a loss term that rewards correct site geometry, and check that the chain accuracy does not fall. Build a curated training set with careful handling of duplicates, since many metalloproteins are near-copies. Keep the test families strictly separate from the training families.

## What counts

Meeting all targets earns full credit. Partial credit goes to a model that meets the metal-site target on held-out metalloproteins without losing chain accuracy, even if the cofactor target is missed.
