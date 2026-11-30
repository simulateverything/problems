---
id: fast-hybrid-functional-for-solid-band-gaps
title: Fast hybrid functional calculations for band gaps in solids
short: A faster way to run a more accurate electron calculation for crystals, which gives band gaps closer to measured values than the standard method.
field: materials
tags:
- hybrid-functionals
- band-gap
- density-functional-theory
- solids
- electronic-structure
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Screening groups could report band gaps that match measurements within a small error, for many crystals, without the cost that keeps hybrid calculations off most screening lists.
target:
- metric: Band gaps of 50 held-out semiconductors and insulators, against measured gaps
  goal: Mean absolute error ≤ 0.2 eV
- metric: Wall time for a 100-atom cell with a standard k-point grid, one H100 GPU, against the reference hybrid code on one 64-core CPU node
  goal: ≥ 10 times faster
- metric: Total energy against the reference hybrid code on the same inputs, for the same held-out crystals
  goal: Difference ≤ 1 meV per atom
compute: A GPU for each calculation. The main cost is the exact-exchange term, which scales with the number of k-points and bands.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: An open plane-wave code with hybrid functional support, to use as the reference for the speed and energy checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The standard density functional approximation underestimates band gaps of semiconductors and insulators, sometimes by a large amount. Hybrid functionals mix in a share of exact exchange and give much better gaps for most crystals. The cost is high, because the exact exchange term needs many pairs of electron states, and a calculation can take many times longer than a standard one.

This cost keeps hybrid calculations off most large screening lists, which then rely on the cheaper method and its known errors. Faster algorithms exist, but they are not always available in open codes, and they are not always checked on many held-out crystals.

The ask is a fast and accurate hybrid calculation for solids, which runs on one GPU many times faster than the reference, gives band gaps within the error limit on crystals held back from testing, and matches total energies of the reference code.

## Why it matters

Groups that screen semiconductors for solar cells, LEDs and electronics would use it on day one. They would run their list of candidates, and rank them by a gap that they can trust before choosing what to synthesise.

## The benchmark

Status: **needed**.

Reference data are measured band gaps from published compilations of experiments on semiconductors and insulators, and total energies from the reference hybrid code on the same inputs. The benchmark keepers hold back 50 crystals with their measured gaps, which are not released. The harness reports the gap error on the held-out set, the speed against the reference code, and the energy agreement.

## What exists today

Hybrid functionals are available in several open plane-wave and localized-basis codes, and fast versions exist that use screening or better k-point sampling. These methods give accurate gaps for many crystals, but their cost is still high for large sets. Few open tools are tested on a large held-out set of gaps with a GPU speed target.

## Where to start

Pick one open code with a hybrid functional, and time the exact exchange term on a 100-atom cell. Test a faster exchange algorithm, such as one with a screened kernel, against the full reference on a few crystals. Check the energy and the gap at each stage. Then run the held-out set and compare the gaps with measured values. Keep the method's parameters fixed during testing.

## What counts

Meeting the target needs the gap error, the speed-up and the energy agreement together. Partial results are a verified speed-up with the reference energies on a set of crystals, and a gap error within the limit on one class of semiconductors.
