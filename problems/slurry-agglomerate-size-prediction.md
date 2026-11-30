---
id: slurry-agglomerate-size-prediction
title: Carbon and binder agglomerates in battery slurry during mixing
short: A simulator that predicts how carbon and binder clump together in battery slurry, so makers can choose mixing settings before a production run.
field: energy
tags:
- slurry mixing
- agglomerates
- discrete element method
- battery electrodes
- particles
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Makers could test mixer speeds, blade shapes and mixing times on a computer, and keep the conductive network intact without trial production runs.
target:
- metric: Agglomerate size distribution (D50 and D90) compared with a fully resolved particle-scale reference simulation on 20 held-out mixing setups; mean relative error
  goal: ≤ 10%
- metric: Fraction of conductive carbon in the largest connected cluster after mixing, compared with the reference; mean absolute error
  goal: ≤ 0.02
- metric: Wall time for one 10⁶-particle mixing run, one NVIDIA H100 GPU
  goal: ≤ 2 h
compute: Several GPU-months to build and validate the model, including reference runs. Each candidate run takes one GPU for a few hours.
starting_points:
- name: Project Chrono
  url: https://github.com/projectchrono/chrono
  note: Open multibody and granular dynamics engine with discrete-element methods.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Battery slurry is a thick liquid that holds active particles, carbon additives and binder. The carbon and binder are very fine and tend to clump into agglomerates during mixing. The clumps decide whether the carbon forms a continuous network that carries electrons through the electrode. Mixing settings such as blade speed and mixing time change the clumps, and the effects are hard to predict from first principles.

The problem is to write a particle-scale simulator for a mixer that predicts the size distribution of the agglomerates and the connectivity of the conductive carbon after mixing. It should respond correctly to changes in blade speed, mixing time and solid content.

A working tool would let a plant tune its mixing recipe on a computer before running a costly batch.

## Why it matters

Slurry formulators and process engineers choose mixing recipes for each new active material. On day one, a formulator would run a sweep over blade speeds and mixing times, pick the settings that keep the conductive network connected, and send only those to a pilot mixer.

## The benchmark

Status: **needed**.

Reference data come from fully resolved discrete-element simulations of the same mixer, run with a fixed open code and documented contact parameters. Twenty mixing setups are held out, chosen once by the benchmark keepers and never used in model development. The harness compares agglomerate size percentiles and the connected carbon fraction on these setups, and measures run time on one H100 GPU.

## What exists today

Discrete-element codes can simulate mixers, but resolving every fine carbon particle makes them slow for design sweeps. Coarse-grained and empirical models are fast but are usually tuned to one material and one mixer. Agreement with measured agglomerate sizes is often reported as qualitative, and predicting the percolation of the carbon network is rarely checked against reference data.

## Where to start

Begin with a coarse-grained model in which carbon and binder are represented by larger effective particles with calibrated cohesion. Calibrate cohesion and shear-rate dependence on a small set of fully resolved runs. Then test on mixing settings outside the calibration range. Track the connected carbon fraction explicitly, because a model that gets sizes right but loses the network will fail the electrical performance it is meant to predict.

## What counts

A submission meets the target if all three lines are met on the 20 held-out setups. Partial credit goes to a model that meets the size line but not the network line, and to a calibrated mixer model that others can reproduce on a second mixer geometry.
