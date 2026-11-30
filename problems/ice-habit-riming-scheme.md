---
id: ice-habit-riming-scheme
title: A snow and graupel scheme that gets fall speeds right
short: A way to predict how fast snowflakes and rimed ice grains fall, based on their shape, which controls where snow lands.
field: climate
tags:
- snow
- graupel
- fall speed
- riming
- ice microphysics
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Models could predict where snow falls and melts, which matters for water supply and for ice sheet surface mass balance.
target:
- metric: Predicted terminal velocity error for snow and graupel, against particle-resolved calculations across sizes (relative error)
  goal: ≤ 20 %
- metric: Surface snowfall in a test storm, against a particle-resolved reference (relative error)
  goal: ≤ 15 %
- metric: Wall time per 10⁶ grid-cell time steps, one 64-core CPU node
  goal: ≤ 5 s
compute: Tens of GPU-days to build particle-resolved references. The scheme itself is cheap to run once fitted.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Snow and hail-like ice grains, called graupel, form when ice crystals collect supercooled droplets. How fast they fall depends on their shape, their mass, and how much they are coated with rime. Fall speed decides how far snow travels before it reaches the ground.

Climate models usually assume a fixed shape for each ice particle. This gives a simple fall speed, but it can be far from the real value. Snow is often predicted to fall in the wrong place, and the snow depth in mountains and polar regions is uncertain.

This problem asks for a snow and graupel scheme that predicts fall speed and riming from particle properties. It should match particle-resolved calculations across sizes and predict surface snowfall well in test storms.

## Why it matters

Hydrologists, polar scientists and climate modellers would use it on day one to estimate snowfall and its timing over mountains and ice sheets. A better scheme would reduce a large source of error in snow forecasts and projections.

## The benchmark

Status: **needed**.

The reference is particle-resolved calculations of fall speed for snow and graupel of different shapes and densities, plus particle-resolved storm simulations. Storm cases are split into training and held-out sets, and the held-out set is generated after the scheme is frozen. The harness reports fall speed errors across sizes, surface snowfall error in held-out storms and the cost on one 64-core CPU node.

## What exists today

Most climate models use a fixed particle shape, or a small set of shapes, for snow and graupel. Fall speed formulas exist for several shapes, but they often assume simple density laws. Particle-resolved approaches capture the shape and rime effects but are too costly for model grids. The mismatch between shape and speed is a known source of snowfall error.

## Where to start

Build a set of particle-resolved fall-speed values for snow and graupel with a range of rime amounts and shapes. Fit a scheme that uses mass, rime fraction and maximum dimension as inputs. Check that it reproduces the fall speed of a known shape before fitting to the full set. Then test the fall speeds inside a storm model and compare surface snowfall with a reference run.

## What counts

Meets the target if all three lines pass on held-out storms. Partial credit for a scheme that passes the fall-speed line across sizes, or one that matches snowfall in one storm type but not in all.
