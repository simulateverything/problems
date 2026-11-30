---
id: bottom-up-polymer-coarse-graining
title: Automatic bottom-up coarse-graining for arbitrary polymer chemistry
short: A tool that reads an atomic simulation of a polymer and builds a simpler bead model that gives the same chain behaviour.
field: soft-matter
tags:
- coarse-graining
- polymer
- force field
- multiscale
- inverse methods
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: A chemist could turn a new polymer into a fast bead model in a day, without expert hand-tuning of each bead.
target:
- metric: Radial distribution functions between beads against the atomistic reference, averaged over the test set
  goal: ≤ 3 % mean deviation
- metric: Chain radius of gyration at the test temperature, against the atomistic reference, for chains of 50 to 200 monomers
  goal: ≤ 5 % deviation
- metric: Time to build a bead model from an atomistic trajectory, one 64-core CPU node
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Atomistic reference trajectories take days on a GPU for each polymer. The tool itself needs one CPU node for each fit.
starting_points:
- name: GROMACS
  url: https://www.gromacs.org
  note: Standard atomistic engine for producing the reference trajectories.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the coarse model and is the usual target for exported bead potentials.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A coarse-grained model replaces groups of atoms with one bead. This makes a polymer simulation many times cheaper, but the beads must be tuned to behave like the atoms they stand for. The usual approach is bottom-up. It fits the bead interactions so the bead model reproduces structure measured in an atomistic run.

The fitting is the hard part. Each new polymer needs its own mapping of atoms to beads, its own fitting method and its own checks. Results can look right for pair structure and still get chain size wrong, because the fit ignores the chain connectivity.

The task is a tool that takes an atomistic trajectory and returns a bead model for a new polymer with no hand tuning. It should choose the mapping, fit the interactions and test the chain-level results against the atomistic reference.

## Why it matters

Polymer chemists use coarse models to screen new materials before making them. On day one, an automatic tool lets them test ten candidate chemistries in a week, instead of spending months on each by hand.

## The benchmark

Status: **needed**.

The reference is a set of atomistic trajectories for each test polymer, produced with a public force field in GROMACS. The held-out part is a set of polymers and temperatures the developers do not see during tuning. The harness compares pair structure and chain size with the atomistic data and measures the build time on one 64-core node.

## What exists today

Iterative Boltzmann inversion and force matching are established bottom-up methods, and several open tools automate parts of them. These tools often fit pair structure well but drift on chain size or on different temperatures. A general tool that handles connectivity and checks chain-level results is not yet standard.

## Where to start

Pick two simple polymers and one atomistic reference trajectory each. Use a fixed mapping of about three heavy atoms per bead first. Fit pair potentials with iterative inversion, then check the radius of gyration. Add bonded and angle terms from the chain statistics. Next, automate the mapping choice and run the same pipeline on new polymers. Keep a fixed test set of chemistries so results are comparable.

## What counts

A tool meets the target if it passes the structure, chain-size and build-time lines on the held-out polymers. Partial credit goes to a tool that passes pair structure alone, and to one that passes on a single polymer family.
