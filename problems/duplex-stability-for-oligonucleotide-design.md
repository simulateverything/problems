---
id: duplex-stability-for-oligonucleotide-design
title: Predicting how strongly short DNA or RNA strands pair
short: A quick tool that predicts how stable a short DNA or RNA pair is, to help design primers and probes.
field: biology
tags:
- oligonucleotides
- duplex stability
- primer design
- thermodynamics
difficulty: 12
benchmark: needed
status: open
reviewed: false
unlocks: Labs could check every primer and probe for stability before ordering it, which saves failed reactions and wasted reagent.
target:
- metric: Mean absolute error of predicted duplex free energy at 37 °C, against measured values for held-out oligonucleotides
  goal: ≤ 0.5 kcal/mol
- metric: Mean absolute error of predicted melting temperature, against measured values for held-out oligonucleotides
  goal: ≤ 2 °C
- metric: Time for 100,000 duplex calculations, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Fitting and checking the parameters needs a few CPU-days on public melting data. Predictions run on a laptop.
starting_points:
- name: NUPACK
  url: https://www.nupack.org
  note: Open nucleic acid design and thermodynamics software, a reference for duplex energies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Primers and probes are short strands of DNA or RNA that pair with a target sequence. If they bind too weakly, the reaction fails. If they bind too strongly, they can stick to the wrong place. Choosing a good strand means knowing how stable each pair is at the reaction temperature, and that depends on the exact sequence and its neighbours.

Nearest-neighbour rules have been used for decades to estimate duplex stability, and they work well for standard conditions. They are less reliable for unusual sequences, for modified bases, and for salt and buffer conditions that differ from the ones in the original measurements. Mismatches near the ends and dangling bases add further uncertainty.

The problem asks for a fast, open predictor that takes a pair of short nucleic acid sequences, with their salt and temperature, and returns the duplex free energy and melting temperature. It should be accurate across sequence types, and it should say when a sequence is outside its tested range.

## Why it matters

Molecular biology labs and diagnostic developers check strand stability before they order or run an assay. On day one, a lab would screen a panel of primers and probes and drop the ones with poor predicted stability before any wet-lab test.

## The benchmark

Status: **needed**.

Reference data are measured duplex free energies and melting temperatures for short DNA and RNA oligonucleotides from published thermodynamic studies. Sequences are held out by sequence family, and a blind set of measurements that were not public at the time the code was frozen gives the final score. The harness reports energy and melting temperature errors, and runtime on one 8-core laptop CPU.

## What exists today

Nearest-neighbour parameter sets and open tools such as NUPACK give good estimates for standard DNA and RNA duplexes. Errors grow for modified bases, mismatches and unusual salt conditions, and the parameter sets differ between tools. Melting temperatures are often predicted within a few degrees for simple cases, with larger errors for complex designs.

## Where to start

Start from a standard nearest-neighbour parameter set and fit correction terms for mismatches and terminal effects on a public melting dataset. Test the salt correction on conditions held out from the fit. Report a flag when a query lies outside the tested range. Keep the code small and dependency-free so it runs on any laptop.

## What counts

Full credit needs the energy, melting temperature and runtime targets on the blind set. Partial credit goes to a predictor that meets the energy target on standard DNA duplexes and flags the other cases.
