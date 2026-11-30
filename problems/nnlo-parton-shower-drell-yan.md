---
id: nnlo-parton-shower-drell-yan
title: NNLO-accurate parton shower matching for Drell-Yan production
short: A matching method that gives Drell-Yan lepton pair events the second-order QCD corrections in the total rate and the shape of the spectrum, with showers.
field: particle
tags:
- nnlo
- shower-matching
- drell-yan
- precision-qcd
- event-generation
difficulty: 92
benchmark: needed
status: open
reviewed: false
unlocks: Drell-Yan samples used for W mass and parton distribution fits could be produced with second-order accuracy, which narrows a major theory uncertainty.
target:
- metric: Total Drell-Yan cross section in a fixed invariant mass window against an NNLO fixed-order calculation at the same scales, relative difference
  goal: ≤ 0.5%
- metric: Transverse momentum spectrum of the lepton pair against a measured spectrum at the same energy, χ² per bin over 20 bins
  goal: ≤ 1.1× reference
- metric: Wall time for 10⁸ matched events, one 1000-core CPU cluster
  goal: ≤ 96 h
compute: NNLO inputs are costly, and validation samples are large. Production needs a cluster for several days.
starting_points:
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: Framework with NLO matching and tools that give a starting point for NNLO studies.
- name: Sherpa
  url: https://sherpa-team.gitlab.io
  note: Generator with NNLO-accurate Drell-Yan samples in its framework.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Drell-Yan production, where a quark and an antiquark annihilate to a lepton pair, is one of the best-measured processes at hadron colliders. Its total rate and shape are predicted to second order in the strong coupling, but a shower adds the soft and collinear radiation that the fixed-order calculation does not give in full detail. Combining the two at second order means that the shower and the NNLO calculation must agree in every region, without double counting.

The matching is difficult because the NNLO calculation contains subtractions for infrared divergences, and the shower has its own logarithmic accuracy. Both have to be combined so that the total rate is correct and the spectrum at small transverse momentum is right. Few groups have built such a matched sample, and the validation is demanding.

The ask is a matched Drell-Yan sample that reproduces the NNLO total rate in a stated mass window and matches measured transverse momentum spectra within the reference's χ².

## Why it matters

The W boson mass measurement and the fits of parton distributions both depend on Drell-Yan predictions at high precision. Second-order showered samples would reduce the theory uncertainty in these measurements and in the search for new heavy bosons.

## The benchmark

Status: **needed**.

The reference is a published NNLO calculation for Drell-Yan in a fixed mass window, with its total rate and transverse momentum spectrum. Measured spectra from a public collider experiment at the same energy serve as the comparison data. The held-out part is a mass window not used in development, with the NNLO reference computed after the method is frozen. The harness compares the total rate, the spectrum and the wall time on a 1000-core CPU cluster.

## What exists today

NNLO results for Drell-Yan are available as fixed-order calculations, and NNLO-accurate showered samples have been developed for some processes in dedicated frameworks. The matching is still at an early stage for this process in general-purpose generators. Differences between approaches appear at small transverse momentum, and public tests across many distributions are limited.

## Where to start

Reproduce the NNLO total rate for Drell-Yan in one mass window from the published calculation. Match a shower at NLO, and compare the total rate and the transverse momentum spectrum. Add the second-order corrections in the stated scheme, and check the double counting at each step. Test the held-out mass window last, and vary the shower settings to measure the sensitivity.

## What counts

The matched sample meets the target when its total rate and spectrum match the held-out NNLO reference and the measured data within the stated limits, at the stated cost. Partial credit goes to an NLO-matched Drell-Yan sample with the correct total rate, and to a validated NNLO total rate in one mass window.
