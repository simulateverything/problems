---
id: automatic-receiver-function-moho
title: Automatic receiver-function analysis of crustal thickness
short: A tool that reads earthquake recordings from seismic stations and estimates how deep the boundary between crust and mantle lies beneath each one.
field: earth
tags:
- receiver-functions
- moho
- crustal-structure
- seismology
- automation
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Crustal thickness maps could be produced for every permanent station in a network as soon as new data arrives, rather than only for stations a specialist has time to check.
target:
- metric: Median difference from expert-picked Moho depths on 200 withheld stations
  goal: ≤ 3 km
- metric: Fraction of withheld stations with a reliable estimate, judged by the benchmark keepers' quality flags
  goal: ≥ 80 %
- metric: Time per station, one laptop CPU
  goal: ≤ 1 min
compute: Each station needs a few years of teleseismic recordings and a short computation on a laptop. A full check across a network takes an afternoon.
starting_points:
- name: ObsPy
  url: https://github.com/obspy/obspy
  note: Handles reading, filtering and selecting teleseismic events, which are the first steps of the method.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a distant earthquake sends waves through the ground beneath a seismic station, some of the energy is converted into a different wave type at each boundary inside the Earth. The boundary between the crust and the mantle, called the Moho, is one of the strongest of these boundaries. Analysing the delay between the direct wave and the converted one gives an estimate of the crust's thickness below the station.

In practice the method needs careful choices. Events must be selected, noisy traces discarded, and the deconvolution stabilised. Each station is often analysed by hand, and different analysts can pick different depths for the same data. This makes large maps slow and inconsistent.

The task is to write an automatic tool that selects events, computes receiver functions, estimates the Moho depth and attaches a reliability flag. Its estimates should agree with careful expert picks on stations it has not seen before.

## Why it matters

Geologists and hazard teams use crustal thickness to understand how mountains and basins form, and to build better velocity models for earthquake location. On day one, a group could process a whole network and flag the stations that need a closer look.

## The benchmark

Status: **needed**.

Recordings for a withheld set of 200 stations come from public archives such as the IRIS Data Management Center (https://www.iris.edu). Expert Moho picks are made by the benchmark keepers on those stations, using a procedure fixed before the tool is frozen. The tuning set is separate, and the tool is not allowed to see the withheld picks. The harness reports median depth difference, the fraction of reliable estimates and time per station on one laptop CPU. Reference numbers come from the benchmark keepers' own runs of the trusted reference code on the same inputs, and the held-out inputs are generated after the code is frozen.

## What exists today

Receiver-function analysis is established, and several research groups have open scripts for it. Results usually depend on expert choices about event selection and filtering, and the scripts are often specific to one dataset. Automated Moho estimates exist in some regional studies, but there is no widely used, validated tool that works across networks with the same settings.

## Where to start

Begin with one network that has published expert picks. Write the event selection and deconvolution steps, and check the receiver functions by eye against a few known stations. Add an automatic depth picker, and compare it to the expert picks on the tuning stations only. Add the reliability flag last, and tune it to match the benchmark keepers' quality choices on the tuning set.

## What counts

Meeting the depth line and the reliability line earns full credit. Partial credit goes to a tool that meets the depth line on one network, or to one that runs within the time line but with a looser depth target.
