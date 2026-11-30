---
id: classifier-two-sample-surrogate-test
title: Calibrated classifier test for checking surrogate event samples
short: A statistical test that asks whether a classifier can tell a surrogate's events from full simulation, with a calibrated p-value.
field: particle
tags:
- two-sample-test
- classifier-test
- validation
- surrogate-models
- statistics
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Surrogate samples could be accepted or rejected with a stated sensitivity, so that users know how large a mismodelling the check can find.
target:
- metric: Fraction of injected mismodellings, of size 5% in a single distribution, detected at a 5% false-positive rate, on synthetic data
  goal: ≥ 80%
- metric: False-positive rate on samples drawn from the same distribution, at a nominal 5% level
  goal: 4% to 6%
- metric: Wall time to test 10⁶ events against 10⁶ reference events, one 64-core CPU node
  goal: ≤ 30 min
compute: Training a classifier on a few million events. The test itself is cheap.
starting_points:
- name: Delphes
  url: https://cp3.irmp.ucl.ac.be/projects/delphes
  note: Fast detector simulation that can generate reference and surrogate samples for tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A surrogate that produces collider events needs a check that its distributions match the full simulation. Comparing one histogram at a time misses correlations, and testing many histograms raises the chance of a false alarm. A classifier trained to separate the two samples can find differences in many variables at once, and its output gives a test statistic.

The classifier test is only useful if its p-value is calibrated. Overfitting makes the test too sensitive, and a classifier that is too weak misses real problems. The sensitivity depends on the training sample size and on the classifier's capacity, and that sensitivity must be stated.

The ask is a test that uses a classifier to compare two event samples, reports a calibrated p-value, and states the smallest mismodelling it can detect at the stated false-positive rate.

## Why it matters

Users of surrogate samples need to know whether the samples are good enough for their analysis. A standard, calibrated test lets each group choose a safe threshold and report the result in a comparable way.

## The benchmark

Status: **needed**.

The benchmark uses synthetic event samples drawn from analytic distributions that are set by a script with a fixed seed, and injected mismodellings of known size in one or more variables. The held-out part is a set of mismodelling types, such as correlations or tails, added after the test is frozen. The harness measures the false-positive rate on identical samples and the detection rate for injected effects, and times the test on one 64-core CPU node.

## What exists today

Classifier-based two-sample tests are established in statistics and have been used in particle physics for reweighting and for checking simulations. Calibration of the p-value by permutation is standard. The sensitivity of such tests to specific types of mismodelling, and the choice of classifier, are less well documented across applications.

## Where to start

Generate two synthetic samples with the same distribution, and build the classifier test with a permutation-calibrated p-value. Check the false-positive rate at 5%. Inject a 5% shift in one variable, and measure the detection rate. Then add correlated shifts and tails, and record the detection rate for each type.

## What counts

The test meets the target when its false-positive rate is calibrated and its detection rate meets the stated limit on the held-out mismodellings. Partial credit goes to a calibrated test for identical samples, and to a documented detection rate for one type of mismodelling.
