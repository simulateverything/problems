---
id: modified-rna-stability-prediction
title: How base modifications change the shape and stability of RNA
short: A tool that predicts how chemical modifications on RNA bases change its local shape and how stable it is.
field: biology
tags:
- rna modifications
- pseudouridine
- stability
- nucleic acids
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Teams making RNA drugs and vaccines could choose which modifications to add, using the predicted shape and stability instead of trial and error.
target:
- metric: Change in melting temperature for modified versus unmodified RNA duplexes, held-out modifications, against measured values
  goal: MAE ≤ 1.5 °C
- metric: Correct direction of stability change (more or less stable) across held-out modifications, against measured values
  goal: ≥ 85%
- metric: Time per modified RNA of 30 nucleotides, one 8-core CPU node
  goal: ≤ 1 min
compute: Fitting the modification parameters needs a few CPU-weeks of simulations and public melting data. Each prediction is quick.
starting_points:
- name: NUPACK
  url: https://www.nupack.org
  note: Open nucleic acid thermodynamics software, a base for stability models.
- name: RNAcentral
  url: https://rnacentral.org
  note: Public RNA collection with records of modified sequences.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Natural RNA carries dozens of chemical modifications, and drug makers add some to therapeutic RNA on purpose. A modification can make the chain more stable, reduce unwanted immune responses, or change how the RNA folds. Choosing the right one for a sequence is a design problem, and it is usually done by testing several in the lab.

Most stability models were built for unmodified RNA and use standard parameters. Each modification changes local stacking, hydrogen bonding and the surrounding water in its own way. Measured data exist for a few common modifications, and the effects can depend on where in the chain the modification sits.

The problem asks for a tool that takes an RNA sequence with a set of modifications, and predicts the change in duplex stability and local shape for each one. It should work for modifications it was not fitted on, at least as a range, and it should say when it is guessing.

## Why it matters

Teams that make RNA therapeutics and diagnostic probes choose modifications to balance stability and safety. On day one, a team would list the candidate modifications for a therapeutic RNA and see which ones keep the duplex stable at body temperature.

## The benchmark

Status: **needed**.

Reference values are measured melting temperatures for modified and unmodified RNA duplexes from published thermodynamic studies. Modifications are held out, so the test set contains chemistries not used for fitting. A blind set of recent measurements, held by the benchmark keepers, gives the final score. The harness reports melting temperature error, direction accuracy, and runtime on one 8-core CPU node.

## What exists today

Nearest-neighbour models of unmodified RNA are open and fairly good. Effects of common modifications on stability are known for a few chemistries, but not for most. Predictions for new modifications rely on simulations or analogies, and their error is often larger than for standard RNA.

## Where to start

Start from a standard RNA stability model and add modification terms, fitted on the modifications with measured data. Use simulation of single modified duplexes to set the terms for new chemistries. Test on held-out modifications, and report a range rather than a single value where the data are thin.

## What counts

Full credit needs the melting-temperature, direction and runtime targets on the blind set. Partial credit goes to a model that meets the direction target across held-out modifications and reports ranges for the rest.
