---
id: spectrum-matching-unknown-identification
title: Identifying unknown molecules by matching measured and predicted spectra
short: Matches a measured infrared or NMR spectrum of an unknown sample against predicted spectra of candidate molecules, and ranks the best matches.
field: chemistry
tags:
- identification
- spectrum-matching
- infrared
- nmr
- structure-elucidation
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: A chemist with an unidentified sample could get a ranked list of likely structures from a spectrum in minutes, and see which candidates the data support and which they do not.
target:
- metric: Fraction of held-out unknown molecules whose correct structure is in the top 5 of a ranked list of 10,000 candidates
  goal: ≥ 80%
- metric: Time to rank 10,000 candidates against one measured spectrum, one 16-core CPU node
  goal: ≤ 10 minutes
- metric: 'Pass/fail: the output lists the spectral features that support each match'
  goal: 'Yes'
compute: Needs fast spectral predictions for all candidates, which can be precomputed once and stored. Each query is a matching step over the stored set.
starting_points:
- name: NIST Chemistry WebBook
  url: https://webbook.nist.gov/chemistry/
  note: Public source of measured infrared spectra that a matching tool can be tested on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chemist often has a sample and a measured spectrum, and no idea what the sample is. Matching the spectrum against a library of known compounds works only if the compound is in the library. Predicted spectra can cover candidates that have never been measured, but they must be good enough to rank the right answer near the top.

The matching step must cope with noise, solvent peaks and impurities, and it must say why a candidate matches, so the chemist can judge the result.

The task is to build a matching tool that ranks candidate structures against a measured spectrum, with a stated hit rate on held-out unknowns, and that shows which features support each match.

## Why it matters

Analytical and synthetic chemists identifying unexpected products would use it on day one. It is a way to narrow a large candidate list before a costly confirmation step.

## The benchmark

Status: **needed**.

Reference data are measured spectra of molecules from public libraries, with the true structure known. Candidate sets of decoy structures are built for each unknown. The benchmark keepers hold out a set of unknowns not used in tuning the matching score. The harness reports top-5 hit rate and matching time on the stated CPU node.

## What exists today

Library search with measured spectra is standard practice and works well when the compound is in the library. Predicted-spectrum search exists in some research tools, and it helps when the compound is not in a library. Its hit rate depends strongly on the quality of the predictions, and open tools for this are limited.

## Where to start

Start with measured infrared spectra and a library of known compounds, and test whether the true structure is found. Then add predicted spectra for a set of candidates that are not in the library. Measure the hit rate with and without the predicted set. Use a matching score that you can explain in a sentence, and report how it fails on noisy spectra.

## What counts

Meets the target if the hit-rate, timing and explanation lines all hold on held-out unknowns. Partial credit goes to a tool that reaches the hit rate for a stated class of molecules, with the class named.
