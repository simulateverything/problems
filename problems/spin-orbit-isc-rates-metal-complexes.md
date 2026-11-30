---
id: spin-orbit-isc-rates-metal-complexes
title: Intersystem-crossing rates for light-emitting metal complexes
short: Estimates how fast an excited molecule switches between spin states, which decides whether it glows or gives its energy away as heat.
field: chemistry
tags:
- intersystem-crossing
- spin-orbit
- phosphorescence
- metal-complexes
- rates
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Teams making phosphorescent emitters for displays and sensors could rank candidate metal complexes by how efficiently they emit, before they synthesise them.
target:
- metric: Mean absolute error of log10 of intersystem-crossing rate vs measured rates, held-out complexes
  goal: ≤ 0.5 log units
- metric: Mean relative error of spin-orbit coupling matrix elements vs relativistic multireference reference, small model complexes
  goal: ≤ 10%
- metric: Wall time for one rate estimate for a 60-atom complex, one 32-core CPU node
  goal: ≤ 1 day
compute: Needs spin-orbit couplings between many excited states, plus sampling of vibrations. The cost depends strongly on how many states are included.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An excited molecule can change its spin, a step called intersystem crossing. Heavy metal atoms make this step fast, and that decides whether the molecule emits light as phosphorescence or loses the energy without light. Light-emitting metal complexes are used in displays and sensors, so the rate matters for design.

The rate depends on spin-orbit coupling, a relativistic effect that is large for heavy metals. It also depends on the vibrations that help the switch happen. Current estimates often disagree with each other and with measurements, and different approximations can give answers far apart.

The task is to build a tool that computes the coupling and the rate for metal complexes with a stated accuracy, checked against measured rates and reference couplings.

## Why it matters

Materials chemists designing phosphorescent emitters would use it on day one to rank complexes. A good estimate before synthesis saves time on the bench and points chemists to the molecular features that matter.

## The benchmark

Status: **needed**.

Reference data are measured phosphorescence and intersystem-crossing rates from published work, for a set of complexes. Relativistic multireference spin-orbit couplings for small model complexes give a second check. The benchmark keepers hold out complexes. The harness reports the rate error and the coupling error on the stated CPU node.

## What exists today

Spin-orbit couplings can be computed in several quantum chemistry packages. Rate estimates for heavy-metal complexes can be off by large factors, and different approximations disagree. Results for a new complex usually need expert set-up, and the answer depends on which excited states are included.

## Where to start

Start with small iridium or platinum model complexes, where relativistic reference couplings can be generated with an existing code. Check the coupling matrix elements first, then add vibrational averaging. Compare rates to measurements on a few published emitters. Record which states were included and why, since the answer depends on that choice.

## What counts

Meets the target if the rate and coupling lines both hold on held-out complexes on the stated node. Partial credit goes to a method that gets the couplings right and the rates within one order of magnitude, stated honestly.
