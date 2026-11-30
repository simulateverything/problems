---
id: automated-nmr-resonance-assignment
title: Assigning NMR peaks to atoms automatically from standard spectra
short: A tool that matches the peaks in a protein's NMR spectra to the atoms they come from, without a person doing it by hand.
field: biology
tags:
- nmr
- resonance assignment
- spectra
- automation
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: NMR labs could assign a new protein in a day instead of months, and move quickly to structure or binding studies.
target:
- metric: Fraction of backbone resonances assigned correctly, on held-out proteins against manual assignments in the BMRB
  goal: ≥ 90%
- metric: Fraction of side-chain resonances assigned correctly on the same held-out proteins
  goal: ≥ 75%
- metric: Time to assign a 150-residue protein from standard spectra, one 8-core laptop CPU
  goal: ≤ 30 min
compute: Validating the method needs a few CPU-days on public spectra. Each assignment runs in under an hour.
starting_points:
- name: BMRB
  url: https://bmrb.io
  note: Public archive of NMR assignments and spectra, the reference for testing.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

NMR spectra of proteins are crowded, and every peak must be matched to one atom in the chain before any structure or binding study can use it. Matching is done with a set of standard spectra that link each atom to its neighbours. For a protein of 150 residues the number of peaks is in the thousands, and the work is slow and error-prone when done by hand.

Automated tools exist, but they struggle when the spectra are noisy, when peaks overlap, or when the protein is partly unfolded. A mistake early in the chain can propagate through the rest of the assignment. Users often need to correct the output, and they can only do so efficiently when the tool says where it is unsure.

The problem asks for a tool that takes the standard spectra of a protein and its sequence, and returns the assignment of each peak, with a confidence for each. It should be checked against manual assignments on proteins it has not seen, and it should show clearly the peaks it cannot place.

## Why it matters

Protein NMR groups use assignments as the first step for almost every study of a protein's structure or binding. On day one, a lab would load its spectra, run the tool, and check the flagged peaks instead of assigning the whole protein by hand.

## The benchmark

Status: **needed**.

Reference assignments are manual assignments of published proteins held in the BMRB, with their spectra where available. Proteins are held out, and a blind set of new spectra, kept back by the benchmark keepers and assigned by experts, gives the final score. The harness reports backbone and side-chain assignment accuracy, and runtime on one 8-core laptop CPU.

## What exists today

Automated assignment tools are open and used in many labs, and they perform well on clean spectra of folded proteins. Accuracy falls with noise and overlap, and for partly unfolded proteins. Confidence scores are often coarse, so the flagged peaks are not always the wrong ones.

## Where to start

Build a peak-matching graph from the standard spectra, and score candidate assignments against the sequence with a probabilistic model. Use a confidence score per peak from the best and second-best assignments. Test on held-out proteins from the BMRB, and report the accuracy on flagged versus unflagged peaks separately.

## What counts

Full credit needs the backbone, side-chain and runtime targets on the blind set. Partial credit goes to a tool that meets the backbone target and flags the peaks it leaves uncertain.
