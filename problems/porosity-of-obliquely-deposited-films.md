---
id: porosity-of-obliquely-deposited-films
title: Porosity and column shape in angled-deposition films
short: A simulator for thin films grown at a steep angle, which form tilted columns and open pores that change how the film behaves.
field: materials
tags:
- thin-films
- porous-films
- glancing-angle
- shadowing
- simulation
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Sensor and optics teams could pick a deposition angle that gives the porosity they need, without building a series of test coatings.
target:
- metric: Column tilt angle against measured tilts on held-out deposition angles, same material
  goal: Error ≤ 3°
- metric: Film density from simulated pores, against measured density for the same films
  goal: Error ≤ 3 percentage points
- metric: Wall time for a 10⁶-atom film, one 64-core CPU node
  goal: ≤ 1 hour
compute: A single CPU node per run. A parameter sweep needs many runs, which is cheap on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When atoms arrive at a steep angle, the tall parts of a growing film shade the lower parts. The result is a film made of tilted columns with open pores between them. Such films are used in optical coatings, gas sensors and battery electrodes, because the pores set how light, gas or ions pass through.

Simple geometric rules give the column tilt from the deposition angle, but they miss the effects of surface diffusion, which can change the tilt and the pore size. Growers need to predict density and pore structure for a given material and angle.

The ask is a simulator that grows such films atom by atom, includes basic diffusion, and reports tilt, density and pore size. It should reproduce the known geometric rules at high mobility and differ from them where measurements show a difference.

## Why it matters

Optical coating and gas sensor engineers would use it on day one. They would set a deposition angle and a surface mobility, check the density and pore size, and decide which angle to try in the chamber.

## The benchmark

Status: **needed**.

Reference data are measured column tilts and film densities from published angled-deposition experiments on several metals and oxides, with the source of each value listed. The benchmark keepers hold back a set of angles and materials that is not released.

The harness reports tilt error and density error on the held-out set, and times a 10⁶-atom run on one 64-core CPU node.

## What exists today

Geometric shadowing rules give the column tilt for a given deposition angle, and they are quick. Those rules ignore diffusion, so they fail for materials where atoms move on the surface. Lattice growth codes can show the columns, but few are tuned for measured densities across several materials.

## Where to start

Build a lattice growth model that includes shadowing and a simple surface diffusion rule. Check it first against the geometric tilt rule at high surface mobility, where that rule should hold. Then fit the diffusion rate to measured tilts for one metal, and test on a second metal. Report density from the pore fraction, and compare it with measured values.

## What counts

Meeting the target needs the tilt error, density error and run time together. Partial results are a model that matches the geometric rule at high mobility, and a fit to measured tilts for one metal.
