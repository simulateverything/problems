---
id: automated-qmmm-boundary-setup
title: Automatic QM/MM boundary setup for enzyme reaction models
short: Builds the quantum part and the classical part of an enzyme model automatically, so that the boundary between them is set the same way every time.
field: chemistry
tags:
- qm-mm
- enzymes
- embedding
- automation
- boundary
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme chemists could set up a reaction model for a new enzyme in a day, rather than spending weeks on the boundary choices by hand.
target:
- metric: Mean absolute error of reaction energies vs published high-level QM/MM or cluster results, held-out enzyme reactions
  goal: ≤ 2 kcal/mol
- metric: Fraction of held-out enzyme models built with no manual edits to the boundary
  goal: ≥ 90%
- metric: Wall time for model setup and one single-point QM/MM energy for a 20,000-atom enzyme, one 32-core CPU node
  goal: ≤ 4 hours
compute: A single-point QM/MM energy for a large enzyme takes hours on a CPU node. Setup itself is fast, but the energies are needed to check the boundary.
starting_points:
- name: CP2K
  url: https://github.com/cp2k/cp2k
  note: Open-source code with QM/MM options that a boundary tool could drive.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Enzymes are large proteins, too big to treat fully with quantum mechanics. Chemists use QM/MM: a small quantum region around the reaction and a classical region for the rest. The cut between the two is where most of the errors come from, and the choices there are made by hand, often differently by each group.

The boundary involves link atoms, charge treatments and which residues belong in the quantum region. A poor choice can shift a reaction energy by several kcal/mol, which is larger than the effects being studied.

The task is to build a tool that sets up the quantum and classical regions and the boundary from a protein structure, using fixed rules, and to show that its reaction energies match high-level references on held-out enzymes.

## Why it matters

Computational enzymologists and drug-discovery teams studying enzyme mechanisms would use it on day one. A standard setup makes results comparable between groups, and it lets a student start a new enzyme without weeks of set-up.

## The benchmark

Status: **needed**.

Reference data are reaction energies from published high-level QM/MM or cluster calculations on enzyme models, and measured barriers where they exist. The benchmark keepers hold out enzymes not used in tuning the rules. The harness reports reaction energy errors and the fraction of automatic setups on the stated CPU node.

## What exists today

Open and commercial QM/MM tools support the boundary choices, and many groups publish their own protocols. The protocols differ, and the boundary is often tuned for each enzyme. Few tools automate the choices and test them on a set of held-out enzymes.

## Where to start

Start with a small enzyme with a well-documented reaction and published reference energies. Build the model with a fixed set of rules for the boundary and the link atoms. Compare the reaction energy with the reference. Then test on enzymes held out from rule design. Write down every rule and its reason, so that a second group can rebuild the same model.

## What counts

Meets the target if the reaction energy and automation lines both hold on held-out enzymes on the stated node. Partial credit goes to a set of rules that works for one enzyme class, with the class named.
