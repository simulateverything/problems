---
id: pdf-luminosity-uncertainty-tool
title: Parton luminosity tool with replica uncertainties for LHC predictions
short: A tool that computes parton luminosities for a given collider energy, with uncertainties from a PDF set, for use in cross section estimates.
field: particle
tags:
- parton-luminosity
- pdf-uncertainties
- lhc
- cross-sections
- tools
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Anyone estimating a cross section at a new collider energy could get the parton luminosity and its uncertainty in one step, with the correct treatment of correlated replicas.
target:
- metric: Parton luminosity for gluon-gluon and quark-antiquark channels against a reference calculation at 13 TeV, relative difference
  goal: ≤ 0.1%
- metric: Replica-based uncertainty against the reference for the same PDF set, relative difference in the uncertainty
  goal: ≤ 2%
- metric: Time to compute a luminosity table over 100 invariant masses, one laptop CPU
  goal: ≤ 10 s
compute: Small. The work runs on a laptop, using stored PDF sets.
starting_points:
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Standard library for loading PDF sets and their replicas.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A parton luminosity tells how many pairs of partons, such as two gluons or a quark and an antiquark, are available at a given invariant mass in a proton-proton collision. Multiplied by a partonic cross section, it gives the hadron-level cross section. It is the quickest way to estimate how a new process scales between collider energies, and it is often the first step in a feasibility study.

The luminosity depends on the PDF set, and its uncertainty comes from the replicas of that set. The uncertainty depends on the method used to combine the replicas, and some tools combine them incorrectly, which gives misleading error bars.

The ask is a small tool that computes parton luminosities and their replica uncertainties for standard channels, using a documented combination rule, and that agrees with a reference calculation.

## Why it matters

Theorists and experimentalists use luminosities to scale cross sections between collider energies, and to decide whether a search is worth running. Correct uncertainties prevent over-confident estimates in these early studies.

## The benchmark

Status: **needed**.

The reference is a published luminosity calculation at standard collider energies, using a public PDF set with replicas. The held-out part is a second PDF set and an energy not used in the validation, chosen after the tool is frozen. The harness compares the luminosities and their uncertainties with the reference, and times the calculation on a laptop CPU.

## What exists today

Luminosity tables are available from several collaborations and from standard PDF tools. They are accurate, but the replica combination is sometimes done by hand, and the rules differ. A single small tool with documented rules, which checks the replica treatment, is not commonly used.

## Where to start

Load one PDF set with replicas and compute the gluon-gluon luminosity at one energy, comparing with a published table. Add the quark-antiquark channel and the replica uncertainty with a stated rule. Check the rule against a second PDF set, and extend to a range of energies.

## What counts

The tool meets the target if its luminosities and uncertainties match the reference within the stated tolerance on the held-out set. Partial credit goes to correct luminosities for one channel, and to a documented replica rule checked on two PDF sets.
