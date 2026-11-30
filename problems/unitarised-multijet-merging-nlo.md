---
id: unitarised-multijet-merging-nlo
title: Unitarised multi-jet merging at next-to-leading order for six-jet events
short: A merging scheme that combines event samples with up to six jets, each at next-to-leading order, into one sample with no double counting and a stated total cross section.
field: particle
tags:
- multijet-merging
- nlo
- parton-showers
- jets
- event-generation
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Multi-jet backgrounds in searches could be modelled with one sample that has correct total rates and correct shapes at high jet multiplicity.
target:
- metric: Total cross section of the merged sample against the sum of fixed-order NLO results for each jet multiplicity, relative difference
  goal: ≤ 1%
- metric: Ratio of cross sections for four jets to five jets, against a measured ratio at the same energy, relative difference
  goal: ≤ 10%
- metric: Wall time to produce 10⁷ merged events with up to six jets, one 64-core CPU node
  goal: ≤ 5 days
compute: NLO inputs for each multiplicity, then showering and merging. Production samples need a large cluster for days.
starting_points:
- name: Sherpa
  url: https://sherpa-team.gitlab.io
  note: Generator with multi-jet merging and NLO matching in one framework.
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: NLO calculator used for the fixed-order inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Events with many jets are common at the Large Hadron Collider, and they are hard to predict. A fixed-order calculation with six jets is very expensive at next-to-leading order, and a shower alone does not give the correct rate for hard, well-separated jets. Multi-jet merging combines samples with different jet multiplicities, so that each part of phase space is covered once, with the right weight.

The main difficulty is double counting, and unitarity: the sum over multiplicities must give the correct total cross section. Several schemes achieve this at leading order, but at next-to-leading order the subtraction terms are more complicated, and the total rate can drift with the shower settings.

The ask is a merging scheme that produces a sample with up to six jets, each at next-to-leading order, whose total rate matches the sum of the fixed-order inputs, and whose ratios of jet rates agree with measured values.

## Why it matters

Searches with many jets, and studies of QCD radiation at high multiplicity, depend on background samples with correct rates. Merged samples with correct totals reduce the uncertainty that comes from scaling the samples by hand.

## The benchmark

Status: **needed**.

The reference is the sum of fixed-order NLO cross sections for each multiplicity at the same scales, plus published measured jet cross section ratios at the same energy. The held-out part is a set of jet rate ratios measured after the scheme is frozen, and a process not used in tuning. The harness compares total rates and ratios, and records the wall time on a 64-core CPU node.

## What exists today

Multi-jet merging at leading order is well established, and NLO merging for up to several jets is implemented in major generators. Agreement with data is good for many jet observables, but the total rates depend on the scheme and on the shower settings. Higher multiplicities at NLO are expensive, and the systematic checks are demanding.

## Where to start

Merge the NLO samples for Z plus zero and one jet, and check the total rate against the fixed-order sum. Add the two-jet sample, and check unitarity at each step. Measure the four-to-five jet ratio against the measured value. Vary the shower settings to find the sensitivity of the total rate.

## What counts

The merged sample meets the target when its total rate and jet ratios match the held-out reference within the stated limits at the stated cost. Partial credit goes to a unitary merge of two multiplicities, and to a documented sensitivity study of the total rate to shower settings.
