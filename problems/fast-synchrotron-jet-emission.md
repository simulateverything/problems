---
id: fast-synchrotron-jet-emission
title: Fast synchrotron emission model for jets from simulation output
short: A quick tool that turns the output of a jet simulation into the radio light it should produce, to compare with telescope images.
field: astrophysics
tags:
- synchrotron
- jets
- radio emission
- post-processing
- radiative transfer
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Simulation groups could produce synthetic radio maps for every run in a study, so that jet models are judged against images as well as power.
target:
- metric: Agreement of total flux density with a full ray-traced calculation for a set of test jets, relative error
  goal: ≤ 5 %
- metric: Time to produce one synthetic image from a jet snapshot, one 64-core CPU node
  goal: ≤ 1 min
- metric: Licence of the code
  goal: OSI-approved licence, builds from source
compute: A synthetic image runs in minutes on a CPU node. Checking the tool against a reference ray tracer needs a few hours of compute.
starting_points:
- name: ipole
  url: https://github.com/AFD-Illinois/ipole
  note: An open ray tracer for emission near black holes, useful as a reference for radiative transfer.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A jet from a black hole or a neutron star carries electrons moving close to the speed of light in a magnetic field. These electrons emit synchrotron light, mostly at radio wavelengths. To compare a simulation with a radio image, one must work out how much light the jet emits, and how it is bent and absorbed on its way to the telescope.

Full ray-tracing calculations give accurate images but are slow, and they must be repeated for every viewing angle and frequency. Simpler estimates ignore absorption or the effects of the jet's motion, and can be wrong by large factors for fast-moving flows.

The problem asks for a fast emission model that takes a jet snapshot and returns a synthetic image or flux. It must agree with full ray tracing for a set of test jets, and it must include the effects of relativistic motion and absorption.

## Why it matters

Radio astronomers compare synthetic images with observed jets to test models of their speed and magnetic field. Simulation groups use the same images to judge whether a jet model is realistic before they publish it.

## The benchmark

Status: **needed**.

Reference fluxes come from a full ray-traced calculation with a public code, on a set of test jets with known geometry. Some test jets are held back by the benchmark keepers and chosen after the tool is frozen. The harness reports the relative flux error on that set and the time to make one image on the stated CPU node.

## What exists today

Public ray tracers can compute polarised emission from flow models near black holes, and several jet codes have built-in radio post-processing. These tools are accurate but slow for large sets of snapshots. Simpler estimates are widely used in quick comparisons, but they often neglect absorption or relativistic beaming.

## Where to start

Start from the emission and absorption coefficients for a relativistic electron population, and write a ray integrator that uses a coarse grid for most of the image and refines it where the emission changes fast. Compare with a full ray tracer on a set of test jets, including fast flows. Use the comparison to decide which approximations are safe. Publish the tool with a list of its approximations and the regime where each one holds.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a tool that meets the flux line for slow jets, and to a documented list of approximations with the error each one adds.
