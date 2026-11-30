---
id: fast-ion-slowing-down-reduced-transport-model
title: Reduced model of fast-ion slowing down for transport codes
short: A fast stand-in for the detailed calculation of how heating beam ions slow down in a fusion plasma, for use inside whole-discharge simulations.
field: plasma
tags:
- fast ions
- slowing down
- reduced model
- transport
- heating
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Whole-discharge simulations could include the fast-ion pressure at every step, not a fixed guess.
target:
- metric: Fast-ion pressure and stored energy vs a full beam code on held-out discharges, relative error
  goal: ≤ 10 %
- metric: Fast-ion pressure profile vs the full beam code, held-out discharges, mean relative difference in the core
  goal: ≤ 10 %
- metric: Time per discharge time step, one laptop CPU
  goal: ≤ 10 ms
compute: A laptop CPU for the model. Reference data comes from a full beam code run on a workstation for a set of discharges.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Beam ions carry a large share of the energy in heated fusion plasmas. They slow down over time as they give their energy to the electrons and ions, and their distribution sets the stored energy and the pressure. Transport codes need this pressure at each time step to get the whole discharge right.

The full slowing-down calculation is done by a beam code, which is accurate but costly for every step of a long discharge. The transport code often needs only the pressure profile and the stored energy, and a simpler approach can give those values if it is calibrated correctly.

The problem asks for a reduced model of the fast-ion slowing down that gives the pressure profile and stored energy within the target at each time step of a discharge, and matches a full beam code on held-out discharges.

## Why it matters

Transport and integrated modeling groups need the beam-ion pressure for every discharge simulation. On day one, a team could run a full discharge with beam-ion effects included at each step, for a scenario plan.

## The benchmark

Status: **needed**.

The reference is the fast-ion pressure and stored energy from a full beam code for a set of discharges. The held-out discharges are chosen before the model is built, and a further set is generated after the model is frozen. The harness compares the stored energy and the pressure profile on that set, and times one time step on one laptop CPU.

## What exists today

Reduced slowing-down models are used in integrated modeling codes and track the full beam codes for standard cases. They are calibrated against full calculations and can drift for unusual beam or plasma settings. Full beam codes are accurate, and their cost is the main reason the reduced models exist.

## Where to start

Start with the simplest slowing-down formula and compare its stored energy with the full beam code on a few discharges. Add the density and temperature dependence, and test which term matters most. Calibrate on part of the reference set and keep the rest for testing. Report the beam energies and plasma conditions where the reduced model departs from the full code.

## What counts

A reduced model that meets the stored energy, profile and timing targets on the held-out discharges meets the problem. Partial credit goes to a model that matches the stored energy for one beam energy only, or one that matches the profile but not the total energy.
