---
id: kmc-kink-pair-glide-rates
title: Kinetic Monte Carlo for thermally activated dislocation glide
short: A fast random-event simulation that predicts how a dislocation slowly moves by kinks forming and spreading along it.
field: mechanics
tags:
- kinetic monte carlo
- kink pair
- thermal activation
- dislocation glide
- bcc metals
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Metal modelers could predict the low-temperature strength of a metal from atomic rates, and see which kink process controls it.
target:
- metric: Glide velocity against molecular dynamics with accelerated sampling, at 20 stress-temperature points, mean log error
  goal: ≤ 0.5 decades
- metric: Predicted yield stress against experimental values for three bcc metals at 77 K and 300 K
  goal: within 15 % of measurement
- metric: Time for one velocity curve over 20 stress values, one 16-core CPU node
  goal: ≤ 10 min
compute: Reference rates need accelerated molecular dynamics on a GPU node for several weeks in total. The kinetic Monte Carlo code itself runs on a single CPU node.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Can run the molecular dynamics and barrier calculations that supply the rates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a bcc metal, a screw dislocation moves at low temperature by forming pairs of kinks. A kink is a small step in the line. Kinks form, then spread along the line, and the line advances one step at a time. The speed of this process sets the strength of the metal at low temperature.

The usual analysis uses a simple formula for the kink-pair rate. It works for one stress and one temperature but is not reliable when the stress varies along the line or when the line is pinned. Full molecular dynamics can capture these effects, but it is too slow to sample all the events that matter.

The task is to build a kinetic Monte Carlo model. It takes rates for kink formation, migration and annihilation, computed from atomistic barriers, and simulates how the line moves over long times. It must reproduce molecular dynamics and experimental yield stresses for several bcc metals.

## Why it matters

Physical metallurgists use these models to predict yield stress and to decide which alloying elements raise it. They would use the same model to screen compositions where a full simulation is not possible.

## The benchmark

Status: **needed**.

Reference velocities come from accelerated molecular dynamics runs of a screw dislocation in a single bcc metal. Hold out 20 stress-temperature points and check the model against experimental yield stresses for three metals that were not used in fitting. Measured values come from published tensile or micro-pillar data.

The harness compares velocities with the held-out molecular dynamics results and yield stresses with measurements, and times one velocity curve on a 16-core CPU node.

## What exists today

Kink-pair theory and related analytic models are standard and give reasonable trends with stress and temperature. Kinetic Monte Carlo codes for dislocation glide exist in research groups, but most are fitted to one metal and few are tested on experimental yield data. Their accuracy far from the fitted conditions is not well established.

## Where to start

Start with one pure bcc metal and compute the kink-formation and migration barriers from molecular dynamics or a saddle-point method. Build a simple kinetic Monte Carlo model for one line with fixed stress, and compare velocities with analytic kink-pair theory. Then add stress variation along the line, and compare again with molecular dynamics at 20 points. Finally, apply the same model to a second metal and compare with measured yield stresses.

## What counts

A model that meets all three targets counts as a full solution. Partial credit is given for a model that matches molecular dynamics velocities within the stated error for one metal, or that reproduces measured yield stress trends for at least two metals.
