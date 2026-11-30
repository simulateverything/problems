---
id: nnlo-infrared-subtraction-automated
title: Automated infrared subtraction for NNLO two-to-two processes
short: A general method that cancels the infrared divergences in next-to-next-to-leading order collider calculations, for many processes in one framework.
field: particle
tags:
- infrared-subtraction
- nnlo
- collider-physics
- antenna-subtraction
- perturbative-qcd
difficulty: 90
benchmark: needed
status: open
reviewed: false
unlocks: NNLO predictions for new processes could be generated from one framework, with the subtraction done automatically and the cancellation checked.
target:
- metric: Cancellation of infrared poles and agreement of the total cross section with a published NNLO result for a standard two-to-two process, relative difference
  goal: ≤ 0.1%
- metric: Differential distribution against the reference at 100 bins, χ² per bin on the same events
  goal: ≤ 1.1× reference
- metric: Wall time for one differential NNLO run on a 1000-core CPU cluster
  goal: ≤ 72 h
compute: A full NNLO run needs very many events and a large CPU cluster. Validation runs on a smaller set of events first.
starting_points:
- name: FeynRules
  url: https://feynrules.irmp.ucl.ac.be
  note: Tool for building the model and Feynman rules used in these calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Calculations of collider cross sections at next-to-next-to-leading order contain infrared divergences from soft and collinear emissions. These cancel between real and virtual contributions, but the cancellation has to be arranged by a subtraction scheme, because the real contributions are computed numerically. Each process needs its own subtraction terms, and building them by hand takes years of work.

General methods, such as antenna and sector-based subtraction, aim to cover many processes with one set of rules. They are established for some classes of processes, but the automation and the numerical stability at high multiplicity are still limited, and the technical cost is high.

The ask is an automated subtraction framework for two-to-two processes at NNLO, which cancels the poles to the stated precision, reproduces a published total cross section, and gives differential distributions that agree with a reference.

## Why it matters

NNLO predictions are needed for the most precise comparisons between data and theory, for example in the measurement of Higgs and top quark properties. Automated subtraction would let groups add processes without a multi-year calculation for each.

## The benchmark

Status: **needed**.

The reference is a published NNLO calculation of a standard two-to-two process, with its total cross section and differential distributions. The held-out part is a process not used in the validation, with a reference calculation released after the framework is frozen. The harness checks pole cancellation and the total cross section, compares distributions bin by bin, and records the run time on a 1000-core CPU cluster.

## What exists today

The antenna and sector subtraction methods are established and used for several NNLO processes, including Higgs and dijet production. Automated frameworks exist for some processes, but the coverage of multi-jet processes and the speed of differential runs remain limited. Each new process is a major project, and the results depend on careful numerical checks.

## Where to start

Reproduce the pole cancellation for a simple two-to-two process at NLO first, then at NNLO for one channel. Compare the total cross section with a published result. Build the differential distributions for a few bins and check the χ² with the reference. Automate the subtraction terms for a second process, and test the stability at points near soft and collinear limits.

## What counts

The framework meets the target when the poles cancel, the total cross section and distributions match the held-out reference within the stated limits and the run time is met. Partial credit goes to a correct NLO subtraction for a new process, and to a checked NNLO cancellation for a single channel.
