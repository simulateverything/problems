---
id: bayesian-site-contributions-solar-abundances
title: Bayesian inference of element production sites from solar abundances
short: A statistical tool that estimates how much of each heavy element came from each type of violent event, using the measured solar abundance pattern.
field: astrophysics
tags:
- bayesian inference
- solar abundances
- nucleosynthesis
- element origin
- statistics
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Astronomers and nuclear physicists could see, element by element, which sites are needed to explain the solar system, and could test whether a proposed site model fits within its uncertainties.
target:
- metric: Coverage of withheld solar-system element fractions by the 68 % posterior intervals, on a set of elements not used in fitting
  goal: ≥ 60 %
- metric: Recovery of known contributions in synthetic test cases built from published yield sets, mean absolute error in fraction
  goal: ≤ 0.1
- metric: Wall time for a full posterior run with 10⁶ samples, one 64-core CPU node
  goal: ≤ 12 hours
compute: A full inference run needs many likelihood evaluations on a modest yield table. This is a CPU job of hours to a day on one node.
starting_points:
- name: NNDC (National Nuclear Data Center)
  url: https://www.nndc.bnl.gov
  note: A source of public nuclear data for checking isotope properties used in the yield tables.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The abundances of the elements in the solar system record the sum of many past events. Some elements are made mainly in stellar cores, some in supernova explosions, and some in neutron-star mergers or in the slow neutron capture process in old stars. Each site leaves a characteristic pattern.

Simulations of each site give predicted yields, but their uncertainties are large and their model choices are not always comparable. Fitting the observed pattern with a mixture of site yields is a statistical problem, and the answer depends on how the uncertainties and priors are set.

The problem asks for a tool that infers the fraction of each element contributed by each site, with honest uncertainties. It should accept any set of site yields, should show how strongly the answer depends on the inputs, and should avoid overfitting to the solar pattern.

## Why it matters

Galactic chemists use these fractions to judge which sites matter for each element. Nuclear physicists use them to see which reaction rates would change the mixture. Astronomers use them to compare models of the sites with the solar system.

## The benchmark

Status: **needed**.

Observed solar-system abundances come from published compilations. A set of elements is withheld from fitting and used as the test set. Synthetic tests build mixtures from published site yield sets with known fractions, and the tool must recover them. The harness reports interval coverage on the withheld elements, the recovery error on the synthetic cases, and the time for a full run on the stated CPU node.

## What exists today

Several papers have fitted solar abundances with mixtures of site yields, mostly by least squares or with simple priors. These studies have shown that neutron-star mergers and the slow capture process both have a large role for heavy elements, but the exact fractions depend on the model choices. Few studies report calibrated uncertainties or test the method on withheld elements.

## Where to start

Collect a few published yield sets for each site and place them on a common mass-number grid. Build a likelihood that compares the mixture to the solar pattern, with uncertainties from both the solar data and the yields. Use a sampler that handles correlated parameters, and check it on synthetic mixtures with known answers. Withhold a set of elements and measure coverage. Report a sensitivity table that shows how the fractions move when each yield set is swapped.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a tool that recovers synthetic mixtures within the error line, and to a validated sensitivity table that shows which yield sets change the answer.
