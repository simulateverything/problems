---
id: massive-gas-injection-radiation-model
title: Fast model of radiated energy from massive gas injection
short: A quick model of how much of a fusion plasma's energy a gas puff turns into harmless light, to protect the wall from a disruption.
field: plasma
tags:
- disruption mitigation
- gas injection
- radiation
- reduced model
- tokamak
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Mitigation settings could be chosen per scenario in a design study, instead of using a single fixed gas amount for everything.
target:
- metric: Radiated energy fraction vs measured values on held-out public discharges, absolute error
  goal: ≤ 0.1
- metric: Time to first thermal quench vs measured values, held-out discharges, relative error
  goal: ≤ 25 %
- metric: Time per scenario, one laptop CPU
  goal: ≤ 1 s
compute: A laptop CPU for the model. Reference data is public measured discharges where massive gas injection was used.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A disruption can be made gentler by injecting a large puff of gas into the plasma. The gas cools the plasma and radiates its energy in all directions, so less of it lands on a small patch of the wall. How well this works depends on how much gas is injected, how fast it spreads, and the plasma conditions when it arrives.

The spread of the gas and the radiation depend on the magnetic structure of the plasma, which changes during the disruption. Full simulations are needed to capture that, and they are slow. Simple rules are used to set the gas amount, but their predictions can miss when the plasma is unusual.

The problem asks for a fast model of the radiated energy fraction and the timing of the thermal quench, checked against measured gas injection discharges it was not built from.

## Why it matters

Operators use gas injection as the standard protection against disruptions. On day one, an operator could set the gas amount for a new scenario from a calculation, and see how much heat the wall would take.

## The benchmark

Status: **needed**.

The reference is measured radiated energy fractions and thermal quench times from public massive gas injection discharges, on several devices. The held-out devices are chosen before the model is built, and a further set of discharges is generated after the model is frozen. The harness reports the radiated fraction and timing errors on that set, and times one scenario on one laptop CPU.

## What exists today

Empirical rules link the gas amount to the radiated fraction and are used on several devices. Detailed simulations of gas spreading and radiation exist for a few cases and are slow. Reduced models that cover several devices and are tested on held-out discharges are less common, and the radiated fraction is harder to predict at low gas amounts.

## Where to start

Start from the empirical rule for the radiated fraction and check it on each device. Add the plasma energy and the gas amount as separate terms, and test which one improves the held-out error. Keep the held-out devices out of the fit. Report the devices where the rule gives the largest error, and what is different about them.

## What counts

A model that meets the radiated fraction, timing and speed targets on the held-out discharges meets the problem. Partial credit goes to a model that matches the radiated fraction on one device, or one that gives the timing but not the radiated fraction.
