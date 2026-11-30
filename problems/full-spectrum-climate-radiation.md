---
id: full-spectrum-climate-radiation
title: A climate radiation code that matches line-by-line physics
short: A radiation code, fast enough for a climate model, that agrees with the most detailed calculations of heat transfer in air across the whole spectrum.
field: climate
tags:
- radiative transfer
- line-by-line
- climate sensitivity
- forcing
- spectroscopy
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Climate sensitivity studies could rest on a radiation code that is known to be as accurate as the spectroscopy allows.
target:
- metric: Clear-sky forcing of doubled carbon dioxide, against line-by-line calculations on hidden atmospheric profiles (absolute error)
  goal: ≤ 0.1 W/m²
- metric: Clear-sky and cloudy fluxes across a set of hidden profiles, against line-by-line calculations (RMS error)
  goal: ≤ 1 W/m²
- metric: Wall time for 10⁶ atmospheric columns with 60 layers, one H100 GPU
  goal: ≤ 10 s
compute: Several GPU-months to build and validate the tables and the solver. Line-by-line references take CPU-months for a full set of profiles.
starting_points:
- name: HITRAN
  url: https://hitran.org
  note: The line database that any line-by-line reference depends on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The radiation code in a climate model decides how much heat the air holds at each height. Small errors in its accuracy add up to large errors in climate sensitivity. The most accurate way to compute this is a line-by-line calculation, but it is far too slow for a model.

Fast codes use tables and fits to approximate the line-by-line results. They are accurate for most conditions, but they carry errors from the table construction and from the spectroscopy. Some of these errors are small for present conditions, but they grow for carbon dioxide and water vapour in other climates.

This problem asks for a fast climate radiation code that matches line-by-line results closely for the forcing from doubled carbon dioxide and for a wide range of profiles, and that costs about the same as the best fast codes.

## Why it matters

Climate modellers would use it on day one to check that their models respond to carbon dioxide with the right strength. It would support sensitivity studies and forcing estimates used in assessments.

## The benchmark

Status: **needed**.

The reference is line-by-line calculations for a set of profiles spanning tropical, mid-latitude and polar conditions, with and without clouds. The benchmark keepers hold back a hidden set of profiles, generated after the code is frozen, and they run the line-by-line calculations themselves. The harness reports the forcing error, the flux errors and the wall time for 10⁶ columns on one H100 GPU.

## What exists today

Fast codes such as RRTMGP and its relatives agree with line-by-line results closely for many conditions. Differences grow for some gases and in unusual profiles. Full line-by-line calculations are the reference but are too costly for model use. The limit on accuracy is partly the spectroscopy itself.

## Where to start

Compute line-by-line reference fluxes for a diverse set of profiles and a doubled carbon dioxide case. Run an existing fast code and measure where it departs from the reference. Refit the k-distributions or table weights for the gases and conditions where errors are largest. Check the forcing separately from the other fluxes, and keep the GPU time within the goal.

## What counts

Meets the target if all three lines pass on hidden profiles. Partial credit for a code that passes the forcing line alone, or one that matches line-by-line fluxes for clear skies but misses the cloudy cases.
