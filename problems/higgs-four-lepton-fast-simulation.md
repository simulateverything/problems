---
id: higgs-four-lepton-fast-simulation
title: Fast simulation of Higgs decays to four leptons with detector resolution
short: A fast simulator for a single process, Higgs boson decay to four leptons, that reproduces the detector resolution learned from full simulation.
field: particle
tags:
- higgs-boson
- four-leptons
- fast-simulation
- detector-resolution
- surrogate
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Studies of the Higgs four-lepton channel could use large reconstructed samples for systematic checks, which is useful for tests of the Higgs couplings.
target:
- metric: Four-lepton invariant mass distribution against the full simulation, χ² per bin over 40 bins, 10⁶ events
  goal: ≤ 1.1× full simulation
- metric: Lepton momentum resolution against the full simulation, relative difference in the width
  goal: ≤ 2%
- metric: Time per event on one H100 GPU, against the full simulation on one 64-core CPU node
  goal: ≤ 0.01× full simulation time
compute: Training uses a full simulation sample of the process. Sampling is cheap.
starting_points:
- name: Delphes
  url: https://cp3.irmp.ucl.ac.be/projects/delphes
  note: Fast simulation with lepton resolution models, a useful baseline to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Higgs boson decays to four leptons through two Z bosons, and the resulting four-lepton invariant mass peak is one of the cleanest signals at the Large Hadron Collider. Its shape depends on the lepton momenta, which the detector measures with limited resolution, and on radiation from the leptons. Full simulation of this channel is slow, and the systematic studies that need it are run on small samples.

Parametrized simulations use smearing functions for each lepton, which give the average resolution but not the tails or the correlations between leptons. A learned surrogate can capture the shape of the mass peak and its tails if it is trained on a full simulation.

The ask is a fast simulator for this channel that reproduces the four-lepton mass distribution and the lepton resolution of the full simulation, at the stated fraction of the cost.

## Why it matters

Measurements of the Higgs boson properties in this channel depend on the shape of the mass peak. Fast simulation lets analysts test the sensitivity to resolution and to modelling of the tails with larger samples.

## The benchmark

Status: **needed**.

The reference is a full simulation of the Higgs four-lepton process with a published detector geometry and reconstruction. The held-out part is a set of events at a different Higgs mass or a different lepton flavour mix, chosen after the simulator is frozen. The harness compares the mass distribution and resolution with the full simulation and times sampling on one H100 GPU against the full chain on one 64-core CPU node.

## What exists today

Parametrized fast simulations, such as those used in standard analysis tools, give the average resolution and the peak position well. The tails of the mass distribution and the correlations between leptons are less accurate. Learned models for this channel have been studied, but a validated public simulator with full tails is not standard.

## Where to start

Train a generative model on the lepton momenta from a full simulation of the four-lepton channel at one Higgs mass. Compare the four-lepton mass distribution and the lepton resolution. Add the tails, and measure the agreement at the edges of the peak. Test a second Higgs mass as the held-out case.

## What counts

The simulator meets the target when its mass distribution and resolution match the held-out full simulation within the stated limits, at the stated speed. Partial credit goes to a correct mass peak for one Higgs mass, and to a resolution that matches the full simulation for one lepton flavour.
