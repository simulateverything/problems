---
id: score-compression-simulation-based-inference
title: Score-based data compression for simulation-based inference
short: A way to squeeze a large survey dataset into a few numbers that keep the information about cosmological parameters, so that simulation-based inference becomes practical.
field: cosmology
tags:
- data-compression
- simulation-based-inference
- score
- information
- statistics
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Simulation-based analyses of large datasets would need far fewer simulations, since the compressed summaries keep almost all the information.
target:
- metric: Fisher information in the compressed summaries relative to the full dataset, for 10 cosmological parameters, 200 test simulations
  goal: ≥ 0.95
- metric: Posterior width in Ω_m and σ8 from the compressed data against the full-data reference, max relative difference, 50 mock datasets
  goal: ≤ 3%
- metric: Number of training simulations needed to reach the accuracy lines, reported per test case
  goal: ≤ 10⁴
compute: GPU time for training the compression network, plus simulations of the dataset. A few months of work for a strong team.
starting_points:
- name: sbi
  url: https://github.com/sbi-dev/sbi
  note: A library for the simulation-based inference that the compressed summaries feed into.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A galaxy survey produces a huge amount of data, and most of it is noise for any one question. Simulation-based inference needs to run a simulator for each of many parameter values, and the cost grows with the size of the data. Compressing the data to a few numbers per parameter makes the problem cheaper, but only if the numbers keep the information.

A common choice is the score, the gradient of the likelihood with respect to the parameters. For a model with a known likelihood, the score summarizes the information for each parameter. For simulators, the score must be learned, and a poor fit loses information silently.

The problem asks for a compression method that keeps almost all of the Fisher information, that gives posterior widths matching the full-data analysis, and that needs a modest number of training simulations.

## Why it matters

Teams running simulation-based analyses of large surveys would use it on day one. The compressed summaries let them reuse their simulations across many analyses, which saves a large amount of compute.

## The benchmark

Status: **needed**.

Reference information comes from the full dataset analysis on 200 test simulations, with the simulator and parameter ranges fixed before freezing. A held-out set of mock datasets with parameters outside the training range is chosen by the benchmark keepers after freezing. The harness measures the Fisher information ratio and the posterior widths on 50 mock datasets, and counts the training simulations used.

## What exists today

Score-based and neural compression methods are used in cosmology for simple and moderate-size data. They work well for models close to the training set, but the information loss is not always measured, and the number of simulations needed grows quickly with the number of parameters. A general compression with a validated information ratio is not yet standard.

## Where to start

Start with a simple Gaussian field model where the score is known in closed form, and check that a learned compression recovers the Fisher information. Then move to a simulator with a non-Gaussian likelihood, and learn the score with a neural network. Measure the information ratio and the posterior widths on held-out simulations. Count the training runs at each step.

## What counts

Meets the target if all three lines pass on the held-out mocks. Partial credit for the information ratio met on a closed-form model only, or for posterior widths matched with the training budget line missed.
