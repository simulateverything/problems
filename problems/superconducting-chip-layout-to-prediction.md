---
id: superconducting-chip-layout-to-prediction
title: Layout-to-prediction pipeline for whole superconducting chips
short: One tool that takes a chip drawing and predicts qubit frequencies, couplings and coherence limits, with an uncertainty for each.
field: quantum-tech
tags:
- superconducting
- chip design
- pipeline
- uncertainty
- coherence
- electromagnetics
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: A designer could go from a chip file to a full set of predicted device properties, and see where each number is least certain.
target:
- metric: Qubit frequency error vs measured frequencies on 50 held-out devices, root mean square error
  goal: ≤ 50 MHz
- metric: Coherence limit prediction vs measured T1 on held-out devices, mean absolute error on a log scale
  goal: ≤ 0.3 decades
- metric: Coverage of stated uncertainty, fraction of measured values inside the 90% interval on held-out devices
  goal: ≥ 85%
- metric: Wall time for a 100-qubit chip, one H100 GPU
  goal: ≤ 12 h
compute: The full pipeline needs several GPU nodes for training, with each new chip run on one GPU node. Validation needs measured devices from at least two fabrication runs.
starting_points:
- name: Qiskit Metal
  url: https://github.com/Qiskit/qiskit-metal
  note: Open tool for generating and reading superconducting chip layouts, a natural input stage.
- name: Palace
  url: https://github.com/awslabs/palace
  note: Open electromagnetic solver that can supply the field and capacitance inputs to the pipeline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Designing a superconducting chip means making many linked predictions. The qubit frequency depends on the shape of the metal and the junction. The coupling depends on the spacing and the field, and the coherence depends on loss at the surfaces. Today these steps are done with separate tools, each with its own assumptions, and the results are often combined by hand. Errors from one step carry into the next, and the final numbers rarely come with an honest uncertainty.

A single pipeline that starts from the chip file and returns all the properties, with uncertainty on each, would let designers see the whole chain at once and find the weakest link.

The open problem is that pipeline. It should be checked on real devices that were not used to build it, and its uncertainties should cover the measured values in most cases.

## Why it matters

Chip design groups need a fast, honest estimate of device properties before fabrication, and they need to know which numbers to trust. A tested pipeline turns a set of separate guesses into one design loop that can be repeated for each revision.

## The benchmark

Status: **needed**.

Reference data come from measured devices of at least two fabrication runs, each linked to its chip file, with frequencies from spectroscopy and coherence from repeated T1 measurements. The pipeline is calibrated on the first run and tested on a second run that was fabricated after the code is frozen. The harness reports frequency error, the log-scale T1 error, the coverage of the uncertainty intervals, and the wall time for a 100-qubit chip on one H100 GPU.

## What exists today

Each stage has open tools: layout generators, electromagnetic solvers, circuit models and loss models. Connecting them is usually done by hand, and few workflows report uncertainty on the final properties. Frequency predictions within tens of megahertz are possible for simple layouts with the full solver, and coherence predictions are much less certain. A tested end-to-end open pipeline with honest uncertainty is not established.

## Where to start

Build the pipeline in stages, and test each stage on its own with a fixed interface. Start with frequency and coupling from a known layout family, then add loss. For uncertainty, propagate the spread of the input parameters through each stage and check that the intervals cover measured values on the calibration run. Report the stages where the uncertainty grows fastest, so that users know where a measurement would help most.

## What counts

Meets the target when all four lines are met on the held-out run. Partial credit is given for a pipeline that meets the frequency and coherence lines on one device family, or that meets the coverage line but with intervals too wide to be useful.
