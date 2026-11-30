---
id: chamber-thickness-uniformity-map
title: Thickness uniformity maps for evaporation chambers
short: A geometry tool that predicts how evenly a coating will be spread across a wafer, given the chamber layout and the source position.
field: materials
tags:
- evaporation
- thickness-uniformity
- geometry
- ray-tracing
- thin-films
difficulty: 14
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could check a new chamber layout from its CAD file before building it, and avoid a round of costly rework.
target:
- metric: Thickness at each point of a wafer map against measured profiles from the same chamber, percent error
  goal: ≤ 3 % at each point
- metric: Time to compute a full wafer map, one laptop CPU
  goal: ≤ 10 seconds
- metric: Time from a CAD file to a map with no expert input, one laptop CPU, five chambers
  goal: ≤ 15 minutes each
compute: A laptop is enough. The work is ray tracing from the source to each point on the wafer, with the source distribution as input.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In evaporation, a hot source sends vapour upward, and it coats a wafer above it. The thickness is not even: points far from the source get less material, and the planetary rotation and shadowing by fixtures change the pattern further. Engineers often correct this with masks, which must be designed by trial and error.

A geometric model that traces vapour paths from the source to the wafer can predict the thickness map quickly. The hard part is making the model easy to set up from a drawing, and checking that the predicted map matches the real one.

The ask is a tool that reads a chamber layout and source position, returns the thickness map, and includes a simple calibration step for the source distribution. It must match measured profiles on several chambers.

## Why it matters

Equipment and coating engineers would use it on day one. They would test a new source position or mask shape in software, and see the thickness pattern before any coating run.

## The benchmark

Status: **needed**.

Reference data are measured thickness maps from published evaporation experiments and from chamber measurement reports, with the chamber geometry recorded. The benchmark keepers hold back five chamber layouts that are not released.

The harness reports the point-by-point error on the held-out chambers, the map time on one laptop CPU, and the setup time from the drawing.

## What exists today

Ray tracing tools from optics and vacuum engineering can follow vapour paths, and they are accurate for simple geometry. Few are set up for thickness maps of rotating wafer chambers, and most need an expert to build the model for each chamber. Simple cosine-law estimates are quick but miss the effects of fixtures and rotation.

## Where to start

Write a ray tracer for a point or disc source with a cosine-law angular distribution, and add the wafer rotation as an average over angles. Then add a simple shadowing model for fixtures. Calibrate the source distribution on one chamber and test on another. Keep the chamber description in a plain text format, so that the setup time can be measured fairly.

## What counts

Meeting the target needs the point error, the map time and the setup time together. Partial results are a map that matches one measured chamber within the error limit, and a tool that reads a chamber description without manual edits.
