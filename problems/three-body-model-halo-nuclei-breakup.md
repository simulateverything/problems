---
id: three-body-model-halo-nuclei-breakup
title: Three-body model for breakup of halo nuclei
short: A model that describes a halo nucleus as a core with two loosely bound neutrons, and predicts how it breaks apart in reactions.
field: nuclear
tags:
- halo-nuclei
- three-body
- breakup
- reaction-theory
- radioactive-beams
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Breakup data from rare halo nuclei could be interpreted with a model that treats the two neutrons together, which gives direct information on their correlation.
target:
- metric: Breakup momentum distributions vs. measured data for a two-neutron halo nucleus on a light target
  goal: Within stated uncertainty for ≥ 80% of points
- metric: Wall time for one breakup calculation at one energy, one 64-core CPU node
  goal: ≤ 12 hours
- metric: 'Test: the three-body ground state reproduces the separation energy and radius of the halo for the test cases'
  goal: ≤ 50 keV and ≤ 0.05 fm
compute: Three-body calculations with many partial waves and momenta, for each reaction. Needs a CPU node, core-neutron potentials, and measured data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Halo nuclei are loosely bound systems in which a core and one or two neutrons form a large, diffuse structure. Their breakup in reactions tests how the neutrons are correlated and how the core interacts with the target. A three-body model treats the core and the two neutrons explicitly, and must include the coupling of the breakup to the target. These models are sensitive to the core-neutron potentials and to the way the three-body state is built. Few models treat both the ground state and the breakup consistently for several halo nuclei. The problem asks for a three-body reaction model with consistent ground and continuum states, which reproduces the halo properties and the measured breakup distributions.

## Why it matters

Experimentalists using rare halo-nucleus beams would use the model to interpret breakup measurements and to infer the neutron correlations. On day one, a user computes the breakup distribution for a halo nucleus at one energy and compares it with the measured data.

## The benchmark

Status: **needed**.

Reference data are measured breakup momentum distributions for two-neutron halo nuclei on light targets, and the known separation energies and radii for the same nuclei. The benchmark fixes the nuclei and the core-neutron potentials before the freeze. A held-out set of halo nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the distribution agreement, the ground-state properties, and the run time on one 64-core CPU node.

## What exists today

Three-body models of two-neutron halo nuclei have been built and used to interpret breakup and reaction data for a few systems. They describe the main features of the data, and the neutron correlation is sensitive to the choice of the core-neutron potentials. Most models are tailored to one nucleus. A general model with consistent ground and continuum states for several halo nuclei is not common in open form.

## Where to start

Choose one well-studied two-neutron halo nucleus. Build the three-body ground state with a simple core-neutron potential, and check the separation energy and radius. Compute the breakup on a light target at one energy, and compare the momentum distribution with the data. Vary the core-neutron potentials within their known spread, and record the sensitivity. Then add a second halo nucleus, and check whether the same model parameters work.

## What counts

The target is met when the breakup distributions agree with the data for at least 80% of held-out points, the ground-state properties are within the stated limits, and a run fits the time limit. Partial credit goes to a correct ground state for one halo nucleus, with the breakup comparison documented.
