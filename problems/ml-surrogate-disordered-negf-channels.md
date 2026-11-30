---
id: ml-surrogate-disordered-negf-channels
title: Machine-learned surrogate for transport in disordered nanowire channels
short: A trained model that predicts the current through a rough or alloyed nanowire channel, far faster than a full quantum calculation.
field: electronics
tags:
- machine-learning
- surrogate
- disorder
- nanowire
- negf
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Device teams could screen thousands of rough-edge or alloy channel layouts, and then run full quantum calculations only on the most promising ones.
target:
- metric: Predicted on-current of unseen rough channels, versus full NEGF on 200 held-out geometries (mean relative error)
  goal: ≤ 5 %
- metric: Predicted current of the worst 5 % of held-out geometries, versus full NEGF (maximum relative error)
  goal: ≤ 15 %
- metric: Wall time for one surrogate prediction, one 16-core CPU node, against one full NEGF run on the same node
  goal: ≤ 1 % of NEGF time
- metric: 'Pass/fail: the model reports its own uncertainty and flags geometries outside its training range'
  goal: Pass
compute: Generating training data needs a few thousand full NEGF runs, which may take weeks on a CPU cluster. Training takes hours on one GPU. Prediction is fast.
starting_points:
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: Can generate the transport training data on tight-binding nanowires.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Real transistor channels are never perfect. Edges are rough, and alloy channels have random atoms. Each random layout gives a different current, and a useful study needs many layouts. A full quantum transport calculation for each one is slow, so the number of layouts that can be checked is small. Statistics over disorder are therefore expensive, even though the physics is not new.

This problem asks for a trained surrogate that predicts the current of a disordered channel from its geometry, using a set of full NEGF calculations as training data. The surrogate should generalise to unseen layouts, report its uncertainty and say when it is outside its training range. It should be much cheaper than a full calculation.

The main difficulty is that errors in the rare worst cases matter most for device design, and a surrogate can be accurate on average while failing on the tail.

## Why it matters

Designers use these statistics to set process tolerances, such as how rough an edge may be before yield falls. A fast, calibrated surrogate turns a few weeks of compute into an interactive survey.

## The benchmark

Status: **needed**.

Training data come from full NEGF runs on tight-binding nanowires with edge roughness and alloy disorder, on a 16-core CPU node. The test set holds 200 geometries generated after the model is frozen, with a deliberately heavy tail of rough layouts. The reference is the full NEGF calculation on the same geometry.

The harness reports the mean and worst-case relative error, the coverage of the reported uncertainty, and the time for one prediction against one NEGF run.

## What exists today

Machine-learned models for electronic structure and transport have been trained for bulk materials and small molecules. For nanowire transport with disorder, published work is limited, and it usually covers a few geometry families. Uncertainty estimates are often missing, and tail errors are rarely reported. Full NEGF remains the reference, and it is the only trusted source for worst-case layouts.

## Where to start

Begin by generating a small library of disordered nanowires with known NEGF currents, and fit a simple model that maps geometry features to current. Add an ensemble for uncertainty and check its calibration on held-out data. Then add geometry descriptors that respect the device symmetry. Finally, test the tail: when the model is unsure, it should fall back to a full NEGF run.

## What counts

A surrogate that meets the mean and tail accuracy and speed lines earns full credit. Partial credit goes to a calibrated uncertainty estimate with weaker accuracy, and to a model that matches the mean but fails on the worst 5 % of layouts.
