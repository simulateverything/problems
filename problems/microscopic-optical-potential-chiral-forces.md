---
id: microscopic-optical-potential-chiral-forces
title: Microscopic optical potential from chiral nucleon forces
short: An optical potential built from the forces between nucleons, rather than fitted to scattering data.
field: nuclear
tags:
- optical-potential
- chiral-eft
- microscopic
- nucleon-nucleus
- folding
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Reaction calculations for nuclei without scattering data could use potentials that follow from the forces, which makes predictions for rare isotopes more systematic.
target:
- metric: Elastic angular distributions for proton scattering vs. measured data, targets with mass numbers 12 to 208, energies 20 to 200 MeV
  goal: Within stated uncertainty for ≥ 70% of points
- metric: Wall time for the potential and one scattering calculation on a target of mass 90, one 64-core CPU node
  goal: ≤ 6 hours
- metric: Agreement with a fitted global potential on the same targets at the same energies, angular distributions
  goal: ≤ 20% mean relative difference
compute: Folding integrals over the target density, for each energy and each target. Needs the nuclear densities, a chiral nucleon-nucleon force, and a reaction code.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Optical potentials are usually fitted to scattering data, which makes them reliable where data exist but uncertain elsewhere. A microscopic optical potential is built from the forces between nucleons, folded with the density of the target. In principle it can be used wherever the forces and the density are known. In practice, the treatment of the nucleon-nucleon force at the relevant energies, the density, and the many-body correlations all need care. Existing microscopic potentials give reasonable results for some cases but are usually less accurate than fitted ones. The problem asks for an open microscopic potential from chiral forces that predicts elastic scattering across a wide range of targets, with error bars and a clear comparison to fitted potentials.

## Why it matters

Groups that need reaction inputs for nuclei far from stability would use it where no fitted potential exists. On day one, a user generates the potential for a chosen target, computes the proton elastic distribution, and compares it with a fitted potential.

## The benchmark

Status: **needed**.

Reference data are measured proton elastic angular distributions for targets with mass numbers 12 to 208, and the predictions of a fitted global potential for the same cases. The benchmark fixes the targets and energies before the freeze. A held-out set of targets, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the agreement with the data and with the fitted potential, and the run time on one 64-core CPU node.

## What exists today

Microscopic optical potentials based on nucleon-nucleon forces and nuclear densities have been built and tested for proton scattering. They reproduce the main shape of the angular distributions, but usually with larger differences from data than fitted global potentials. The treatment of the many-body effects, and the choice of force at each energy, are the main sources of the difference. Open codes that combine chiral forces with reaction calculations are not widely available.

## Where to start

Choose one medium-mass target with dense proton data, and fold a simple nucleon-nucleon force with its density at one energy. Compare the angular distribution with the data and with a fitted potential. Add the energy dependence, and test the sensitivity to the density model. Then add the many-body corrections in a standard form, and check the change. Extend to a few more targets, and report the differences from the fitted potentials.

## What counts

The target is met when at least 70% of held-out points agree with the data within stated uncertainty, the run fits the time limit, and the mean difference from the fitted potential is within 20%. Partial credit goes to a correct potential for one target and energy, with the sensitivity reported.
