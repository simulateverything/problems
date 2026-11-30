---
id: nlo-event-weight-emulator
title: Neural emulator for next-to-leading-order event weights
short: A learned model that predicts the weights of next-to-leading-order events, including negative weights, so that fewer costly calculations are needed.
field: particle
tags:
- nlo
- event-weights
- emulator
- neural-networks
- monte-carlo
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: NLO samples with large event counts could be produced for the cost of a fraction of the calculations, which would make large NLO samples routine.
target:
- metric: Predicted event weights against the exact NLO weights at 10⁵ held-out points, relative error on the weight-weighted total
  goal: ≤ 0.5%
- metric: Fraction of events whose weight is predicted with a sign error, held-out points
  goal: ≤ 10⁻⁴
- metric: Speed-up in computing NLO weights for 10⁷ events, one H100 GPU, against the exact calculation on one 64-core CPU node
  goal: ≥ 20×
compute: Training needs many exact NLO weights, which is the expensive part. Sampling the emulator is cheap.
starting_points:
- name: MadGraph5_aMC@NLO
  url: https://launchpad.net/mg5amcnlo
  note: NLO framework that produces the exact weights used for training and tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

NLO event generation produces events with weights, and some of these weights are negative because the virtual corrections are subtracted from the real ones. Each weight requires a loop calculation and a subtraction term, which makes NLO samples much more expensive than leading-order ones. Negative weights also reduce the statistical power of a sample, because they cancel positive events.

A learned emulator of the weight as a function of the event kinematics could replace most of the exact evaluations. The difficulty is that the weights have sharp structures and sign changes, and an emulator that gets the sign wrong can change the total rate in a way that is hard to see.

The ask is an emulator that predicts NLO event weights at held-out points, with a sign error rate and a total rate error within the stated limits, and with a speed-up over the exact calculation.

## Why it matters

Large NLO samples are needed for precision measurements and for the training of other surrogates. Cheaper weights would let groups produce these samples more often and with more statistics.

## The benchmark

Status: **needed**.

The reference is exact NLO weights for a standard process, computed with an established NLO code at fixed scales. The held-out part is a set of phase-space points from a different phase-space region or a different scale choice, chosen after the emulator is frozen. The harness compares predicted and exact weights, counts sign errors and totals, and times the calculation on one H100 GPU against one 64-core CPU node.

## What exists today

Emulators of loop amplitudes and of phase-space weights have been studied for leading-order processes and for some NLO cases, with good accuracy in the bulk. Sign errors and the tails of the weight distribution are the main difficulty. Production NLO generators compute each weight exactly, which keeps them reliable but costly.

## Where to start

Generate exact NLO weights for a 2 → 2 process in a fixed phase-space region, and train an emulator on part of them. Measure the sign error rate and the total rate error on the rest. Add the real and subtraction contributions as separate outputs, and test whether that reduces the error. Then move to a 2 → 3 process and the held-out region.

## What counts

The emulator meets the target when its weights, sign errors and totals meet the stated limits on the held-out points, with the speed-up met. Partial credit goes to an accurate emulator for one 2 → 2 process in one region, and to a measured sign error rate on that region.
