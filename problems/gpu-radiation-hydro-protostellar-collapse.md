---
id: gpu-radiation-hydro-protostellar-collapse
title: GPU radiation hydrodynamics for protostellar core collapse
short: A fast simulation code that follows a collapsing gas cloud as it heats up and glows, so that the first stage of a star's birth can be modelled in detail.
field: astrophysics
tags:
- protostars
- radiation hydrodynamics
- collapse
- gpu
- star formation
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Groups could run many collapse models with different rotation, field and cloud properties, and check the results against the infrared light of young stars.
target:
- metric: Luminosity evolution of a standard collapse test versus a reference radiation-hydrodynamics code, maximum relative error over the collapse
  goal: ≤ 10 %
- metric: Conservation of total energy in a standard collapse test, relative drift
  goal: ≤ 1 %
- metric: Wall time for one collapse from the initial core to the first hydrostatic core, one H100 GPU
  goal: ≤ 48 hours
compute: A single core-collapse run is a few GPU-days. A study of many cores needs a small GPU cluster for several weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A dense core in a cold molecular cloud collapses under its own gravity and forms a protostar surrounded by a disk. As the gas falls in, it heats up and begins to radiate, and that radiation pushes back on the infalling gas. The balance between heating, cooling and gravity sets how fast the star grows and how big its disk becomes.

Simulating this needs a model of the radiation that is accurate in both the thick and thin regimes, and a fluid code that resolves the collapse as the density rises by many orders of magnitude. Both are expensive, and the radiation step is the main cost.

The problem asks for a GPU code that solves the coupled radiation and gas equations for core collapse, with energy conserved and with the luminosity matched to a reference code. It must run a full collapse to the first hydrostatic core in a practical time on one GPU.

## Why it matters

Star-formation theorists use these simulations to explain the mass and spin of young stars and the size of their disks. Observers use the predicted luminosity to interpret the infrared light of protostars.

## The benchmark

Status: **needed**.

Reference solutions come from standard collapse tests and from a high-resolution run of an established radiation-hydrodynamics code. The luminosity history and the energy budget are compared with the reference. A set of core models with rotation and field strengths the code was not tuned on is held back by the benchmark keepers, and their final disk sizes are compared with the reference. Timing is on the stated GPU.

## What exists today

Several research codes solve radiation hydrodynamics for protostellar collapse on CPUs, and some have been ported to GPUs in prototype form. They reproduce standard tests, but long collapse runs with rotation and magnetic fields take weeks, and few studies test their results on a blind set of core models.

## Where to start

Begin from an open radiation-hydrodynamics solver and profile it on one GPU. Check the luminosity and energy budget against a reference code on the standard collapse test. Port the radiation step first, since it dominates the cost. Run a suite of rotating cores, and compare the disk sizes with the reference on held-back cases. Publish the code with its test suite.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a code that meets the luminosity line on the standard test, and to a documented timing result for a shorter collapse on the stated GPU.
