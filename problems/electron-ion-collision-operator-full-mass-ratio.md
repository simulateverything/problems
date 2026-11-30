---
id: electron-ion-collision-operator-full-mass-ratio
title: Electron-ion collision operator with full mass ratio and relativistic corrections
short: A collision rule for electrons and ions in a fusion plasma that keeps the full mass difference and the high-speed corrections, so hot electrons are treated correctly.
field: plasma
tags:
- collision operator
- electron ion
- relativistic
- fokker-planck
- kinetic
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Electron heat exchange and fast electron slowing could be computed with fewer approximations, in fusion and runaway studies.
target:
- metric: Electron-ion energy exchange rate vs a converged reference operator, temperatures from 1 keV to 50 keV, relative error
  goal: ≤ 3 %
- metric: Slowing-down rate of a fast electron vs the reference, relativistic regime, relative error
  goal: ≤ 5 %
- metric: Wall time for one operator evaluation on the benchmark grid, one 64-core CPU node
  goal: ≤ 50 ms
compute: CPU time for the operator. Reference values come from converged calculations with a fine grid on a workstation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a fusion plasma, electrons and ions exchange energy through collisions. The exchange rate depends on their mass difference, which is large, and on the electron temperature, which in a hot plasma is high enough that electrons move at a sizable fraction of the speed of light. Most collision operators make approximations in the mass ratio and the speed, and the errors grow at high temperature.

The full operator keeps those terms, but it is harder to evaluate. The integrals over the two species are coupled, and the relativistic corrections change the form of the collision term at high speed. Simplified formulas are used in transport codes and can be off in the regime that matters most for a burning plasma.

The problem asks for an electron-ion collision operator that keeps the full mass ratio and the relativistic corrections, and gives the exchange and slowing rates that match a converged reference over the temperature range of interest.

## Why it matters

Transport and kinetic groups use the exchange rate in every model of the electron heat balance. On day one, a team could replace a simple formula with this operator and see how the electron temperature shifts in a burning-plasma case.

## The benchmark

Status: **needed**.

The reference is a converged calculation of the electron-ion operator on a fine grid, for temperatures from 1 to 50 keV and for a set of fast-electron speeds. A second set of temperatures and speeds is generated after the operator is frozen and held out. The harness compares the exchange and slowing rates on that set, and times one evaluation on one 64-core node.

## What exists today

Simple electron-ion exchange formulas are standard in transport codes. They are accurate near the thermal regime and less so at high temperature or for fast electrons. Full operators with relativistic corrections exist in a few kinetic codes. Checks of their rates over the full temperature range, against each other, are limited.

## Where to start

Start with the standard non-relativistic exchange formula and compare with the reference over the temperature range. Add the relativistic correction, and check the high-temperature end. Then add the full mass ratio for the fast electron slowing. Use a grid that resolves the high-speed tail. Report the temperatures where the simple formula differs most from the reference.

## What counts

An operator that meets the exchange, slowing and timing targets on the held-out temperatures and speeds meets the problem. Partial credit goes to a correct operator at thermal speeds, or one that gets the exchange rate right but not the fast-electron slowing.
