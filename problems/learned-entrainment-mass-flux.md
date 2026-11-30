---
id: learned-entrainment-mass-flux
title: A learned mixing rate for tall cumulus clouds
short: A trained rule that says how much dry air mixes into a rising cumulus cloud, which sets how tall and wet the cloud gets in a coarse model.
field: climate
tags:
- cumulus
- mass flux
- entrainment
- machine learning
- convection
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Coarse climate models could size their convective clouds from detailed storm data instead of a single fixed mixing rate.
target:
- metric: Cloud-base mass flux and cloud-top height against large-eddy simulation reference profiles, on hidden cases (relative error)
  goal: ≤ 20 %
- metric: Heating and moistening profiles in a single-column test, against the reference (RMS error)
  goal: ≤ 0.5 K per day and ≤ 0.5 g/kg per day
- metric: Cost per column compared with the standard mass-flux scheme, one 64-core CPU node
  goal: ≤ 1.5 times the standard cost
compute: A few GPU-days to fit on large-eddy simulation data. Testing in a single-column model needs a few CPU-hours.
starting_points:
- name: CESM
  url: https://github.com/ESCOMP/CESM
  note: A climate model with a mass-flux convection scheme that a learned rate can be dropped into.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Thunderstorms and tall cumulus clouds carry heat and moisture from the surface into the upper air. A cloud pulls in drier air from its sides as it rises. This mixing, called entrainment, decides how much the cloud dilutes and how high it reaches.

Coarse climate models cannot see individual clouds, so they use a mass-flux scheme. It treats the cloud as a rising plume with an entrainment rate. That rate is usually a fixed number or a simple function, tuned to get the model's climate right. The tuning hides a poor physical picture.

This problem asks for a learned entrainment rule that depends on the local humidity, buoyancy and wind, trained on detailed simulations of clouds. It should match those simulations on cases it did not see and run in a model at a cost close to the standard scheme.

## Why it matters

Climate and weather modellers would use it on day one to test how convection changes heat and moisture transport in their models. A physical entrainment rule would make these changes easier to trust when the climate warms.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of cumulus convection over a range of surface heating, humidity and wind shear. The team holds back a hidden set of simulations, generated after the scheme is frozen, and the benchmark keepers run them. The harness reports the mass flux and cloud-top error, the heating and moistening error in a single-column model, and the cost on one 64-core CPU node.

## What exists today

Mass-flux schemes are the standard for cumulus in climate models. Their entrainment rates are fixed or simple functions tuned to the model's climate. Machine-learned rates have been tested offline on large-eddy data, but few have been run in full column models over long periods. The rate is one of the largest sources of spread between models.

## Where to start

Compute the entrainment rate from a set of large-eddy simulation plumes, following a standard diagnostic. Fit a small model in terms of humidity deficit, buoyancy and shear. Enforce that entrainment is positive and that the cloud dilutes as humidity drops. Test in a single-column model early, since offline skill does not always carry over.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a rule that passes the mass flux line offline, or one that runs stably in a column model but misses the heating line.
