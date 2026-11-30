---
id: reproducible-dft-to-transport-pipeline
title: Reproducible pipeline from DFT to two-probe device transport
short: A workflow that takes a material's quantum calculation through to a transport result, with each step recorded and checked.
field: electronics
tags:
- workflow
- dft
- transport
- reproducibility
- two-probe
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: A device study could be repeated by anyone with the same input file, which is rare for first-principles transport today.
target:
- metric: Fraction of 20 test two-probe devices that reproduce a reference transmission within 2 % when rerun from the same input file on a different machine
  goal: ≥ 95 %
- metric: Wall time for the full pipeline on a 2-probe silicon nanowire with 500 atoms, one 64-core CPU node, excluding DFT time
  goal: ≤ 2 h
- metric: 'Pass/fail: every step writes a versioned record of inputs, code versions and checks passed'
  goal: Pass
compute: Dominated by the DFT step, which is hours to days per device depending on size. The pipeline itself is light, a few hours of CPU time for checks and transport.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: An open DFT suite that the first pipeline stage would run.
- name: SIESTA
  url: https://siesta-project.org
  note: A DFT code with an integrated transport option, useful for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A first-principles transport study has many steps. It needs a structure, a DFT calculation, a choice of leads, a transport calculation and a set of convergence checks. Each step has settings that change the answer. In practice, the steps are often run by hand, with settings that are not recorded, so two groups can get different results for the same device without knowing why.

This problem asks for a pipeline that runs these steps from a single input file and records everything it does. Each stage should check its own convergence, store the code versions and settings, and write a report that someone else can rerun. The end result should be a transmission and current for a two-probe device, with the full history attached.

None of the individual steps is new. The challenge is the glue: making the steps robust to failure, and making the results reproducible on different machines.

## Why it matters

Device groups use this to compare structures and contacts, and to publish results that others can check. A recorded pipeline lets a reviewer rerun a study without asking the original author for their scripts.

## The benchmark

Status: **needed**.

The test set holds 20 two-probe devices, including silicon nanowires and simple two-dimensional channels, with reference transmissions from a trusted run by the pipeline authors on a fixed machine. Ten devices are visible during development, and ten are added after the code is frozen.

The harness reruns each device from its input file on a second machine with a different compiler, then reports the fraction of devices within 2 % of the reference and the wall time for the transport stages on one 64-core CPU node.

## What exists today

Several DFT workflow packages can chain calculations, and some include transport steps. Their records are often incomplete, and reruns on another machine can change results because of solver defaults. Full provenance of settings and checks is uncommon, and most published transport studies do not share the complete input chain.

## Where to start

Begin by writing a single input format that lists the structure, the leads and the convergence settings. Make each stage read that file and write a record of its outputs and versions. Add a check after the DFT step that flags unconverged k-point or cutoff settings. Test the pipeline on a bulk silicon device first, then on a two-probe nanowire, and rerun on a second machine.

## What counts

A pipeline that meets the reproducibility and runtime lines earns full credit. Partial credit goes to a pipeline that reproduces results on one machine but not another, and to one that records provenance without automatic convergence checks.
