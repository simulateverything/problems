---
id: learned-metasurface-unit-cell-surrogate
title: Learned surrogate for metasurface unit-cell response
short: A trained model that predicts how a metasurface cell scatters light in a fraction of a second, checked against full solves.
field: photonics
tags:
- surrogate-model
- machine-learning
- metasurface
- unit-cell
- emulator
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Designers could scan a large library of unit-cell shapes in seconds and run full solves only on the best candidates.
target:
- metric: Transmitted phase of unseen unit cells vs a full-wave reference solver, mean absolute error
  goal: ≤ 3°
- metric: Transmitted amplitude of unseen unit cells vs the same reference, 95th percentile absolute error
  goal: ≤ 2 %
- metric: Time to predict 10⁶ unit cells, one H100 GPU
  goal: ≤ 60 s
compute: Generating training data needs a few thousand full-wave solves on a CPU cluster. Training fits on one GPU within a day.
starting_points:
- name: MEEP
  url: https://github.com/NanoComp/meep
  note: Source of the full-wave training and test solves.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metasurface cell is a small pattern repeated across a sheet. Its response to light depends on its shape, size, material and the wavelength. Full-wave solvers give this response accurately, but each run takes minutes to hours, and a design search needs many runs.

A surrogate is a trained model that learns the response from example solves and then answers in a fraction of a second. Surrogates are useful because they make broad searches affordable. They are also risky, since a model can give confident answers for shapes unlike anything it was trained on.

For that reason, the surrogate must come with an honest error figure and a way to flag inputs outside its range. An accurate model that fails silently on a new shape family is not useful to a designer.

The task is a surrogate that predicts phase and amplitude for new cell shapes, with a stated error on shape families it has not seen, and an out-of-range signal.

## Why it matters

Metasurface designers would use a fast surrogate on day one to screen libraries of cells, then confirm the best few with full-wave runs. The surrogate turns a multi-week scan into an afternoon.

## The benchmark

Status: **needed**.

Reference numbers come from full-wave MEEP solves on randomly drawn cells, which also serve as training and validation data. The test set of 2000 cells is generated after the model is frozen by the benchmark keeper, and includes shape families not used in training, such as new polygon types. The harness measures phase and amplitude error and inference time on the stated GPU, and checks the out-of-range flag on cells placed deliberately outside the training range.

## What exists today

Neural and kernel surrogates for nanophotonic responses appear in many papers and open repositories. They can be accurate inside their training range. They often fail on new shape families or new wavelengths, and few report a reliable out-of-range signal. Full-wave solvers remain the reference, and a surrogate is only as good as its coverage of shape space.

## Where to start

Build a dataset of about 5000 cells drawn from random polygons in one family. Train a small multilayer perceptron that takes shape parameters and wavelength as inputs and returns phase and amplitude. Hold out one whole shape family for testing. Add a small ensemble, and flag cells where the ensemble members disagree. Then test on the held-out family and report errors separately for each family.

## What counts

Meets the target when all three lines pass on the held-out set. Partial credit for accurate in-range prediction with a working out-of-range flag, even if held-out family error is above target.
