---
id: chip-hotspot-temperature-emulator
title: Machine-learned hotspot temperature map for chip layouts
short: A fast learned model that predicts the temperature map of a chip from its power map, without solving the full heat equation each time.
field: electronics
tags:
- surrogate model
- thermal map
- chip hotspots
- neural network
- emulator
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Layout tools could show a temperature map while an engineer moves blocks around, rather than after a slow overnight run.
target:
- metric: Mean absolute error of the full temperature map vs finite-element reference, held-out layouts
  goal: ≤ 2 % of peak rise
- metric: Error in the peak temperature on held-out layouts
  goal: ≤ 3 % of peak rise
- metric: Time per map for a 1 mm² die on a 10 µm grid, one laptop CPU
  goal: ≤ 0.05 s
compute: Training needs a few thousand finite-element solutions, about a day on one CPU node. Inference runs on a laptop.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: Generates the training solutions from the conduction equation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chip's temperature is set by where it draws power. Engineers want to see the temperature map as they place blocks, but a full heat solve for each layout takes minutes to hours.

A learned model can map a power pattern directly to a temperature map. It is trained on many solved examples. The hard part is generalisation. Layouts the model has not seen, with new block shapes and package settings, must still come out right, and the model must not miss a small hot spot.

The task is to build an open emulator with a checked error bound. It is trained on solved examples and tested on layouts it never saw. It should run in a fraction of a second and report where it is unsure.

## Why it matters

Floorplanning and thermal engineers would use it to check hot spots while they move functional blocks around. On day one they could screen hundreds of block placements per hour and send only the worst few to a full solve.

## The benchmark

Status: **needed**.

Training data come from a finite-element conduction solver run on randomly generated power maps and package settings. A held-out set of layouts, including block shapes and package settings absent from training, is solved with the reference and used only for testing. The harness reports the average map error and the error at the hottest point, on fixed hardware (one laptop CPU for inference). Every reported number includes the reference solver settings.

## What exists today

Published learned thermal models for chips exist, trained on simulation data, and they are typically fast. How accurate they are outside their training range is not always reported clearly, and few are released as open, reusable code with held-out tests. The idea works on small cases; a validated, wide-coverage open version is missing.

## Where to start

Generate a small set of solved layouts with a finite-element code and check the solver first. Start with a convolutional model that maps a power image to a temperature image, since the maps share a grid. Add an uncertainty estimate, for example from an ensemble, so the tool can flag layouts it is unsure about. Test on held-out block shapes. Then add package parameters as extra inputs. Keep the training data generator in the release, so results can be repeated.

## What counts

A solution meets the target when the held-out map errors and the peak error are within limits and inference meets the speed limit on a laptop. Partial credit for a working data generator, a trained model that works on simple layouts, and a calibrated uncertainty flag.
