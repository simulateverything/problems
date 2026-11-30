---
id: synthetic-x-ray-emission-imaging
title: Synthetic X-ray emission images from simulated plasmas
short: An open code that predicts the X-ray images that pinhole and tomographic cameras would record from a simulated plasma.
field: plasma
tags:
- synthetic diagnostic
- x-ray imaging
- emission
- tomography
- plasma
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Simulated hot-spot and core shapes could be compared with the same X-ray images the cameras record, with the instrument response included.
target:
- metric: Image intensity vs a full ray-traced reference including filters and detector response, held-out plasmas
  goal: Within 5%
- metric: Emission-region size from the image vs the true simulated size, held-out plasmas
  goal: Within 5%
- metric: Wall time for one camera image on a 512 × 512 pixel grid, one 8-core CPU node
  goal: ≤ 30 s
compute: A ray-traced image through a three-dimensional plasma is light per camera. A full set of cameras and time steps takes an hour on a small node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Pinhole and tomographic X-ray cameras record the light emitted by a hot plasma. The image shows where the hot core is and how it is shaped. The brightness at each pixel is a line integral of the emissivity, after the filters and the detector response have acted on it.

To compare a simulation with these images, the code must ray trace the emission through the camera geometry and include the response of the filters and detector. Missing either can shift the apparent size of the hot region, which is often what the comparison is about.

This problem asks for an open synthetic X-ray imaging code. It must match a full ray-traced reference on held-out plasmas, including the instrument response, and produce an image in seconds on a small node.

## Why it matters

Hot-spot and core teams use X-ray images to judge the size and shape of the hot region. On day one, a team would run the code on a simulated plasma and compare the emission size with the one measured by its camera.

## The benchmark

Status: **needed**.

Reference data are images from a full ray-traced calculation on public camera geometries and filter and detector responses. A held-out set of plasmas is generated with a fixed seed after the code is frozen, and each image is checked against the reference on the same inputs. Measured images from published experiments are used only as a final check.

The harness reports intensity error, size error and wall time on one 8-core CPU node.

## What exists today

Synthetic X-ray imaging codes exist for specific machines and capsule experiments, and general ray-tracing tools can be adapted. Full treatments of filters and detector response are often specific to one instrument. Honest status: the calculation is standard, but an open code that covers many camera types and is checked on held-out plasmas is not common.

## Where to start

Write a ray tracer through a simple emissivity field, and check the image against an analytic projection. Add the filter transmission and a detector response model, then test on held-out plasmas against the reference. Report how the apparent size changes with filter choice, and check that the code handles both pinhole and tomographic geometries.

## What counts

A code that meets the intensity and size targets on held-out plasmas, and produces an image in thirty seconds on one node, meets the goal. Partial credit goes to a code that meets the size target for one camera type only.
