---
id: hcp-dislocation-twinning-mesoscale-model
title: Mesoscale plasticity model for hcp metals with twinning
short: A simulation tool for magnesium-like metals that treats dislocation slip and mechanical twinning together.
field: mechanics
tags:
- hcp metals
- twinning
- dislocations
- mesoscale
- magnesium
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Designers of lightweight magnesium parts could predict when twinning rather than slip controls the shape of a formed part, reducing trial-and-error forming work.
target:
- metric: Stress-strain curves for a magnesium-like polycrystal against experimental data for three loading directions, held out, mean relative error
  goal: ≤ 15 %
- metric: Twin volume fraction at 5 % strain against electron backscatter diffraction measurements, held-out loading path, absolute error
  goal: ≤ 5 percentage points
- metric: Wall time for a 200-grain polycrystal to 5 % strain, one 64-core CPU node
  goal: ≤ 12 h
compute: Calibration needs many polycrystal runs on a CPU cluster, and a few hundred core-days in total. Single runs take hours on one node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Metals with a hexagonal close-packed crystal structure, such as magnesium and titanium, deform by two competing mechanisms. One is slip of dislocations, which is the usual process in metals. The other is mechanical twinning, in which a region of the crystal flips into a mirror-image orientation. Which one happens depends on the grain orientation, the loading direction and the temperature.

Most mesoscale models treat only slip, or they add twinning as a simple switch. This misses the way twins change the local orientation and so change which slip systems are active. The result is poor predictions for forming, where the loading direction changes during the process.

The task is a mesoscale model that treats slip and twinning in one framework. It must track the orientation and the twin volume of each grain, and reproduce stress-strain curves and twin fractions for several loading directions.

## Why it matters

Forming engineers who shape magnesium sheet use these models to predict cracking and the tension-compression asymmetry seen in parts. A model that handles twinning would let them test a new shape before a physical trial.

## The benchmark

Status: **needed**.

Reference data are measured stress-strain curves and electron backscatter diffraction twin fractions for a magnesium-like alloy, in several loading directions. Hold out one loading direction and one texture from calibration, and freeze the calibration before the held-out data are compared.

The harness compares flow curves and twin fractions with the measured data, and times a 200-grain polycrystal run on a 64-core CPU node.

## What exists today

Crystal plasticity models with twinning exist for magnesium and titanium, and some predict the main trends in flow curves. They are usually fitted to one texture and one loading path. Their predictions for twin fraction and for changes in loading direction are less reliable, and few codes are open.

## Where to start

Start from an open crystal plasticity framework that already handles slip in hcp metals. Add a twinning model with a critical resolved shear stress and a volume-fraction update for each grain. Calibrate on one texture and one loading direction, then test on a second direction. Compare twin fractions with the electron backscatter diffraction data. Use the held-out loading direction only for the final check.

## What counts

A model that meets all three targets counts as a full solution. Partial credit is given for a model that matches flow curves for one held-out loading direction within the target error, or for one that reproduces twin fractions for one held-out texture.
