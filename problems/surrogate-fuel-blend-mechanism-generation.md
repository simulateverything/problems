---
id: surrogate-fuel-blend-mechanism-generation
title: Mechanisms for surrogate fuel blends from automatic network search
short: Builds a chemical model for a mixture of fuel components automatically, so that the mixture can stand in for a real fuel in engine and burner simulations.
field: chemistry
tags:
- surrogate-fuel
- fuel-blends
- mechanism-generation
- combustion
- kinetics
difficulty: 56
benchmark: needed
status: open
reviewed: false
unlocks: Fuel developers could test a new blend in simulation before it is made, with the blend's chemistry set by its components rather than by a fixed recipe.
target:
- metric: Mean absolute error in log10 of ignition delay for held-out blends vs measured values
  goal: ≤ 0.25 log units
- metric: Mean absolute error of laminar flame speed vs measured values for held-out blends
  goal: ≤ 8%
- metric: Wall time to generate and validate a mechanism for a blend of four components, one 32-core CPU node
  goal: ≤ 5 days
compute: Automatic network search for several components, followed by validation runs, takes days on a CPU node. The validation runs dominate the cost.
starting_points:
- name: RMG-Py
  url: https://github.com/ReactionMechanismGenerator/RMG-Py
  note: Open-source automatic mechanism generator that can build networks for several components.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Real fuels are complicated mixtures, and simulations use surrogate fuels: a few pure components whose mix stands in for the real one. Building a mechanism for each blend by hand is slow, and each new blend needs fresh work.

Automatic network search can build a combined mechanism from the components, but the cross-reactions between components are the hard part. They are rarely measured, and the blend can behave differently from its parts.

The task is to build an automatic method for blend mechanisms, and to show that it predicts ignition delays and flame speeds of held-out blends within stated errors.

## Why it matters

Fuel developers and engine teams would use it on day one to test blends for ignition and flame behaviour. It cuts the number of physical blends that need to be made and measured.

## The benchmark

Status: **needed**.

Reference data are measured ignition delays and laminar flame speeds of published fuel blends. The benchmark keepers hold out blends not used in tuning the cross-reaction rules. The harness reports ignition and flame speed errors on held-out blends and the run time on the stated CPU node.

## What exists today

Surrogate blend mechanisms are used in research and industry, usually hand-built for a few blends. Automatic generation for blends exists in some research tools. Cross-reactions are often guessed, and few open tools are tested on held-out blends.

## Where to start

Start with a binary blend of two well-studied components. Generate the combined network and compare ignition delay and flame speed with measurements. Then add a third component and test a blend held out from the first tuning. Record which cross-reactions were set by rule and which were fitted. Report the blends where the mechanism fails.

## What counts

Meets the target if the ignition and flame speed lines both hold on held-out blends within the stated time. Partial credit goes to a generator that meets the ignition line for binary blends only, with that limit stated.
