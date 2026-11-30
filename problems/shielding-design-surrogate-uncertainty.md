---
id: shielding-design-surrogate-uncertainty
title: A shielding design surrogate with calibrated dose uncertainty
short: A learned model that predicts dose behind a shield from its design parameters, with honest uncertainty, so that designers can scan many shield options.
field: nuclear
tags:
- shielding
- surrogate
- uncertainty
- dose
- design-optimisation
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Shield designers could search through thousands of layouts for the cheapest one that meets the dose limit, and know how much margin the surrogate leaves.
target:
- metric: Dose at 20 detector points vs full transport runs on 100 blind shield designs, mean relative error
  goal: ≤ 15 %
- metric: Fraction of blind designs whose predicted pass or fail decision is correct against the full transport dose limit
  goal: ≥ 95 %
- metric: Evaluation time for 10⁵ shield designs, one 8-core laptop CPU
  goal: ≤ 5 min
- metric: 'Uncertainty: fraction of blind doses inside the emitted 95 % interval'
  goal: ≥ 93 % and ≤ 97 %
compute: Training on a few thousand full transport runs, each on a CPU or GPU node for minutes to hours. Evaluation on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Shield design is a search. A designer changes thickness, material and layout, and checks the dose behind the shield against a limit. Each check with a transport code takes time, so only a few options are tried. A surrogate can predict the dose for any design in microseconds, but it must be trusted only where it is accurate. The ask is an open surrogate that is trained on full transport runs, tested on blind designs, reports an interval for each dose, and flags designs where its prediction is not reliable. It must agree with full transport on the pass and fail decisions for most blind designs.

## Why it matters

Shielding designers need a fast way to screen layouts before a full check. On day one, a designer scans a set of candidate shields, keeps the ones predicted to pass with margin, and confirms them with a full transport run.

## The benchmark

Status: **needed**.

Reference values come from full transport runs on one hundred blind shield designs, produced with a reference transport code. The designs are held back by benchmark keepers as a blind set, and the author never sees their doses. The harness compares dose predictions, checks pass or fail decisions at the dose limit, checks interval coverage, and times 10⁵ designs on an 8-core laptop CPU.

## What exists today

Surrogates for shield dose appear in research, and some design teams use fitted response models. Their error is usually reported on the training range. Few are released with calibrated intervals and a check on the pass or fail decisions against full transport.

## Where to start

Choose one shield geometry with three design parameters. Run 200 full transport designs on a space-filling set. Train a model on the log of the dose, since dose varies over many orders of magnitude. Check the pass or fail accuracy on 50 fresh designs. Add an ensemble for the intervals.

## What counts

Meeting the target means passing all four lines on the blind designs. Partial credit goes to a surrogate that gets the pass or fail decision right for at least 90 % of fresh designs in one geometry, with calibrated intervals.
