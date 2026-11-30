---
id: gpu-polarised-black-hole-ray-tracer
title: GPU ray tracer for polarised images of black hole surroundings
short: A fast tool that bends light paths around a black hole and shows how polarised light from hot gas would look to a distant telescope.
field: astrophysics
tags:
- ray tracing
- polarization
- black holes
- general relativity
- gpu
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Image models could be run for each simulation snapshot, and polarisation patterns could be fitted to observed images in a few minutes per model.
target:
- metric: Image intensity and polarisation fraction versus an exact or established reference for Schwarzschild and Kerr test cases, maximum absolute error in polarisation fraction
  goal: ≤ 0.01
- metric: Time to render a 512 × 512 polarised image, one H100 GPU
  goal: ≤ 5 s
- metric: Agreement of images on a held-out set of emission models with the reference ray tracer, mean relative error in intensity
  goal: ≤ 2 %
compute: A single image takes seconds on a GPU. Validation needs a few hundred reference renders on a CPU cluster.
starting_points:
- name: ipole
  url: https://github.com/AFD-Illinois/ipole
  note: An open polarised ray tracer for emission near black holes, a natural reference for this check.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A black hole bends the path of light that passes close to it, so the image of the hot gas around it is distorted. Light from this gas is also polarised, and the polarisation pattern records the magnetic field of the emitting region. Measuring that pattern is one of the best ways to see the field near a black hole.

To predict what a telescope would see, one must trace light paths through curved space and add up the emission and polarisation rotation along each path. Full calculations are accurate but slow, and each model needs many renders for different viewing angles and frequencies.

The problem asks for a GPU ray tracer that renders polarised images quickly and matches established codes. It must reproduce exact results for simple black holes, and it must match a reference code on a set of realistic emission models.

## Why it matters

Imaging groups use these renders to fit models to polarised observations of black hole surroundings. Theorists use them to see how a change in the magnetic field or spin changes the image before they publish a result.

## The benchmark

Status: **needed**.

Reference images come from exact solutions for simple black holes and from an established polarised ray tracer for realistic emission models. A set of emission models is held back by the benchmark keepers and chosen after the tool is frozen. The harness reports the polarisation error on the test cases, the intensity error on the held-out models, and the render time on the stated GPU.

## What exists today

Established polarised ray tracers reproduce known test cases and are used to model black hole images. They are typically run on CPUs or in small GPU ports, and a full image can take minutes to hours depending on resolution and emission model. Few tools are validated on a blind set of emission models.

## Where to start

Write a geodesic integrator on the GPU for a Kerr metric, and check it against the exact photon orbits for simple cases. Add polarised radiative transfer along each ray, including Faraday rotation. Compare with a reference ray tracer on emission models that were not used during development. Profile the code and reduce the work for rays that pass far from the hole. Publish the tool with its test suite.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a tool that meets the exact-test line for Schwarzschild cases, and to a timing result on the stated GPU with a validated image set.
