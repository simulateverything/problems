---
id: atmospheric-mechanism-generation-vocs
title: Automatic generation of atmospheric oxidation mechanisms for organic compounds
short: Writes out the chemical steps that a volatile organic compound goes through in the air, for compounds where no one has written the mechanism by hand.
field: chemistry
tags:
- atmospheric-chemistry
- mechanism-generation
- vocs
- oxidation
- air-quality
difficulty: 46
benchmark: needed
status: open
reviewed: false
unlocks: Air-quality modellers could include the products of many more emitted compounds in their models, instead of leaving most of them out.
target:
- metric: Fraction of measured oxidation products of held-out compounds that appear in the generated mechanism
  goal: ≥ 70%
- metric: Mean absolute error of simulated ozone formation in chamber experiments vs measured values, held-out compounds
  goal: ≤ 20% of the measured value
- metric: Wall time to generate a mechanism for a compound of 15 heavy atoms, one 16-core CPU node
  goal: ≤ 6 hours
compute: Mechanism generation is a search over reaction steps, followed by a kinetic model run for validation. Hours on a CPU node per compound is a realistic scale.
starting_points:
- name: RMG-Py
  url: https://github.com/ReactionMechanismGenerator/RMG-Py
  note: Open-source automatic mechanism generator, a base for building atmospheric rule sets.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Volatile organic compounds from plants, traffic and industry react in the air to form ozone and particles. The steps depend on the structure of each compound, and most of the compounds in the air have never had a full mechanism written for them. Those missing steps are a large source of uncertainty in air-quality models.

Automatic generation can produce mechanisms from rules about how groups react. The rules must cover the reactions that matter in the atmosphere, and their rates need checking against chamber experiments.

The task is to build a tool that generates atmospheric oxidation mechanisms for organic compounds, and to show that the products and ozone formation match measured values for held-out compounds.

## Why it matters

Air-quality agencies and atmospheric chemists would use it on day one to add missing compounds to models, and to test which emitted molecules matter most for ozone.

## The benchmark

Status: **needed**.

Reference data are measured oxidation products and ozone formation from published smog-chamber experiments on organic compounds. The benchmark keepers hold out compounds not used in tuning the rules. The harness reports product recall and the ozone error on the stated CPU node.

## What exists today

Automatic generators exist for combustion and pyrolysis, and reaction rule sets for atmospheric oxidation are used in research. Hand-written mechanisms are the standard for the best-studied compounds. Generated mechanisms for many compounds are less tested, and few are checked against chamber data for held-out compounds.

## Where to start

Begin with a small family of compounds with well-studied atmospheric oxidation, such as simple alkenes. Write rules for the main oxidation steps. Generate the mechanism and compare products and ozone with chamber data. Then test the rules on a compound family held out from the design. Keep the rate choices fixed, and report which products are missing.

## What counts

Meets the target if the product recall and ozone lines hold on held-out compounds on the stated node. Partial credit goes to a generator that meets the product line for one compound family, with the family named.
