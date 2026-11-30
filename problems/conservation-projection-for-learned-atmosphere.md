---
id: conservation-projection-for-learned-atmosphere
title: A conservation layer for learned atmosphere models
short: A small correction step that forces a learned atmosphere model to conserve dry air mass and total energy, with minimal change to its forecast.
field: climate
tags:
- conservation
- machine learning
- atmosphere
- projection
- emulator
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Learned atmosphere models could run for years without slowly losing or gaining mass and energy, which is a common cause of drift.
target:
- metric: Drift in global dry air mass over 1000 simulated days, relative to the total
  goal: ≤ 10⁻⁶
- metric: Drift in total atmospheric energy over 1000 simulated days, relative to the total
  goal: ≤ 10⁻⁵
- metric: Forecast error at lead time of five days after the correction, RMSE vs the uncorrected learned model
  goal: ≤ 1.02×
- metric: Extra time per model step, one H100 GPU
  goal: ≤ 5% extra
compute: A few GPU-hours for development on a trained model. Tests take a day on one GPU.
starting_points:
- name: PyTorch
  url: https://pytorch.org
  note: The usual framework for trained atmosphere models, and a place to write the correction as a differentiable step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A physics model conserves dry air mass and energy by construction. A learned model does not. Small errors in mass or energy at each step add up over a long run, and the model drifts. A forecast of a few days can hide this, but a multi-year run cannot.

One fix is a correction step after each model step. It adjusts the output so that mass and energy match the input, and changes the forecast as little as possible. The correction must be simple, differentiable if it sits inside training, and must not distort winds or temperatures in a way that harms the forecast.

This problem asks for a conservation step that can be attached to any learned atmosphere model, keeps mass and energy closed to tight tolerances over long runs, and leaves forecast skill almost unchanged.

## Why it matters

Anyone running a learned atmosphere model for long periods needs the budgets to close. A reusable correction step would let different teams add it to their models, and would remove a common reason for long runs to fail.

## The benchmark

Status: **needed**.

The reference is the same learned model's output without correction, and a physics-based reference run for the same forcing. Test runs use held-out years of forcing that the benchmark keepers generate after the code is frozen. The correction is scored on drift in the global budgets, and on forecast error at five days.

The harness reports the relative drift of dry air mass and total energy over 1000 simulated days, the forecast error at five days, and the extra time per step on one H100 GPU.

## What exists today

Many learned weather and climate models add a simple global mass or energy fix, often in a fixed form. Some report that their models conserve budgets, but the checks are short. Projection methods that enforce several conservation laws at once, with a stated cost to forecast skill, are less often tested over multi-year runs.

## Where to start

Write the global dry air mass and total energy as functions of the model state. Add a projection that scales the fields to match the input budgets. Check the drift over 100 days first. Then compare the forecast error at five days with the uncorrected model. If the correction hurts winds, try distributing it by level or by a weighted norm.

## What counts

Meeting all four targets is a full solution. A correction that closes the budgets but raises forecast error beyond the target earns partial credit for the budget targets.
