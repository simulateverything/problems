---
id: pocket-water-placement-free-energy
title: Free energies of water molecules buried in a binding pocket
short: A tool that finds the water molecules trapped in a protein pocket and estimates how much each one costs or helps to keep in place.
field: biology
tags:
- binding pocket
- water
- hydration
- free energy
- molecular dynamics
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Drug designers could see which waters to keep, displace or replace when they change a ligand, instead of guessing from a single crystal structure.
target:
- metric: Water site positions vs crystallographic waters, 60 held-out pockets, within 1.0 Å
  goal: ≥ 80% of sites recovered
- metric: Free energy of displacing a water, vs a reference method (thermodynamic integration) on 30 held-out sites
  goal: error ≤ 1.0 kcal/mol
- metric: Wall time per pocket, one H100 GPU
  goal: ≤ 2 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Simulations of about 100 ns per pocket, several pockets per test set, plus reference runs. A few thousand GPU-hours for a full test.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for the pocket simulations.
- name: OpenFE
  url: https://github.com/OpenFreeEnergy/openfe
  note: A free energy workflow framework where a water-displacement step could be added.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Protein pockets often hold water molecules that are stuck in place by the protein. Some of these waters are hard to remove, and others leave easily. When a ligand is designed to replace a water, the gain or loss in binding strength depends on how tightly that water is held.

Finding the water positions is the easy part. The hard part is estimating the energy cost of moving each one, because water exchanges slowly and its position is sensitive to the force field and the sampling.

The task is to build an open tool that finds buried water sites in a pocket and estimates the free energy of displacing each one. It should match a reference method on a held-out set, and it should run in hours on one GPU.

## Why it matters

Medicinal chemists and computational chemists who optimise a ligand inside a pocket. They use it on day one to decide which water to target with a new group, and which waters to leave alone.

## The benchmark

Status: **needed**.

Use pockets from experimental structures with resolved water molecules, and hold out a set of pockets that were not used to tune the method. Reference free energies come from thermodynamic integration on the same sites, and are run once on fixed settings. Measure the fraction of crystallographic waters recovered and the error against the reference, and time one pocket on one H100.

## What exists today

Commercial water-analysis tools exist and are used in drug projects, but they are closed. Open methods can place waters from simulations and estimate hydration, and free energy estimates for displacing a water are often rough. The accuracy of open tools on a broad set of pockets is not well documented.

## Where to start

Begin with an open protein-ligand simulation setup and cluster the water positions over a long run. Estimate each site's free energy with a cheap method first, and check it against thermodynamic integration on a few sites. Use replicas to get an honest error bar for each estimate. Document how the water sites are defined, since different cut-offs change the count.

## What counts

Meeting all targets earns full credit. Partial credit goes to a tool that meets the site-recovery and free energy targets on fewer pockets, if the set is reported in full.
