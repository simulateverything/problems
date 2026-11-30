---
id: atom-mapping-for-ligand-pair-transformations
title: Automatic atom mapping between two ligands for free energy runs
short: A tool that lines up the atoms of two related drug molecules, so that a free energy calculation can morph one into the other with few steps.
field: biology
tags:
- atom mapping
- relative free energy
- ligands
- cheminformatics
- maximum common substructure
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Pairs of ligands could be prepared for a free energy run in one step, with the mapping checked, rather than by hand for each pair.
target:
- metric: Agreement of the chosen atom mapping with expert mappings, 300 held-out ligand pairs from published free energy sets
  goal: ≥ 90% of pairs match exactly on the core atoms
- metric: Number of atoms changed per pair, vs the expert mapping, same pairs
  goal: ≤ 110% of the expert count, median
- metric: Wall time per ligand pair, one 8-core CPU
  goal: ≤ 10 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Engineering work for a few weeks. The tests run on a CPU node in minutes.
starting_points:
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Provides substructure matching and chemistry rules that a mapper builds on.
- name: OpenFE
  url: https://github.com/OpenFreeEnergy/openfe
  note: Relative free energy workflows that consume the mapping.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A relative free energy calculation changes one ligand into another, atom by atom. Before it runs, each atom of the first molecule must be paired with an atom of the second, or left to appear or disappear. A good pairing keeps the shared core fixed and changes as few atoms as possible.

The chemistry is simple for small changes but fiddly for ring openings, ring changes and symmetric groups. Many possible pairings look equally good, and the wrong choice can add error or make the run unstable.

The task is to build an open mapper that chooses the atom pairing for a ligand pair automatically, scores the options by how much they change, and gives the same answers as expert chemists on held-out pairs.

## Why it matters

Computational chemists who prepare relative free energy runs for many ligand pairs. They use it on day one to set up a batch of transformations, and to flag pairs where the mapping is uncertain before a costly run starts.

## The benchmark

Status: **needed**.

Use ligand pairs from published relative free energy sets, with expert-checked mappings, and hold out a set of pairs that were not used to tune the scoring. Compare each chosen mapping with the expert mapping on core atoms and on the number of changed atoms. Time the mapping of each pair on one CPU node, and report the median.

## What exists today

Several open and commercial tools map atoms between ligands, and they are used in many relative free energy workflows. They work well for common changes and less well for unusual ring changes. Published comparisons of mapping accuracy on large, held-out sets of pairs are fewer than the tools in use would suggest.

## Where to start

Start with a maximum common substructure search and add rules for rings and symmetry. Score each candidate mapping by the number of changed atoms and the ring changes it implies. Compare against expert mappings on a held-out set, and list the pairs where the mapper and the expert disagree. Keep the ranking rule simple, so that a chemist can see why a mapping was chosen.

## What counts

Meeting all targets earns full credit. Partial credit goes to a mapper that meets the agreement target on held-out pairs, even if the changed-atom target is missed.
