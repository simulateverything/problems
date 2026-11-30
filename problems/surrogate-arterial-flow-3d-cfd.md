---
id: surrogate-arterial-flow-3d-cfd
title: Fast arterial flow surrogate that matches 3D simulations
short: A fast stand-in for detailed blood-flow simulations in arteries, accurate enough to judge narrowing in a vessel.
field: medicine
tags:
- blood flow
- arteries
- surrogate
- cfd
- stenosis
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Clinics could test several stent sizes or vessel plans for a patient in seconds, before the procedure.
target:
- metric: Pressure drop across a narrowing vs 3D OpenFOAM CFD reference on fresh vessel geometries, mean relative error
  goal: ≤ 5%
- metric: Fractional flow reserve (pressure ratio across a narrowing) vs 3D CFD reference on fresh geometries, mean absolute error
  goal: ≤ 0.03
- metric: Wall time for a vessel tree of 100 branches, one 64-core CPU node
  goal: ≤ 1 s
compute: Training data need OpenFOAM runs of several hours each on a CPU cluster, plus one or two GPUs for training. Development takes months.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open CFD toolbox that can produce the 3D reference flows.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Blood flows through arteries that can narrow, which is called a stenosis, or bulge, which is called an aneurysm. Doctors want to know how much a narrowing slows the flow, because this decides whether a stent is needed. The pressure ratio across a narrowing, measured at maximum flow, is one standard measure. It is called fractional flow reserve.

A full 3D computer simulation of flow in a vessel gives a detailed answer, but a single case can take hours. Reduced one-dimensional or zero-dimensional models are much faster, but they can miss local effects near a narrowing.

The problem is to build a surrogate that takes a vessel geometry and returns pressure drop and pressure ratio within stated limits of 3D simulation, on geometries it has never seen.

## Why it matters

Cardiologists deciding whether to place a stent use pressure measures across a narrowing. A surrogate that returns these in seconds lets a clinic compare several what-if options for one vessel before the procedure.

## The benchmark

Status: **needed**.

Reference data are 3D CFD runs in OpenFOAM on a generated library of stenosed and aneurysmal vessel shapes, with steady and pulsatile inflow. The benchmark keepers generate a separate set of shapes after the code is frozen, so the surrogate cannot have been tuned to them. The harness compares pressure drop and pressure ratio with the 3D reference on these shapes, and times vessel trees on the stated CPU node.

## What exists today

One-dimensional and zero-dimensional reduced models of arterial flow are widely used and fast, and 3D CFD is the accuracy reference. Reduced models can miss local effects near a narrowing, and 3D runs take hours each. Open surrogates checked on fresh geometries across a range of narrowing shapes are not common, so their errors on new vessels are not well established.

## Where to start

Generate a library of a few thousand vessel shapes with varied narrowing and bulging, and run OpenFOAM on a subset to create training targets. Start with a one-dimensional model as a baseline and record where it fails. Then train a small neural operator or graph network to predict pressure drop from the geometry, using the baseline result as an input. Hold out whole shape families to test generalisation.

## What counts

Meeting both accuracy lines on fresh geometries within the time limit is a full win. Partial credit for a surrogate that meets the accuracy lines on stenosis shapes only, or for a validated baseline that reports honest errors on new vessels.
