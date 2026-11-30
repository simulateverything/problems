---
id: fast-tritium-retention-model
title: Fast model of tritium retention in tokamak walls
short: A fast model of how much tritium fuel the walls trap over a whole campaign, to keep inventories within safety limits.
field: plasma
tags:
- tritium retention
- fuel inventory
- diffusion
- plasma-facing materials
- tokamak
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Campaign planners could predict tritium inventory for each planned operating schedule, and avoid hitting the inventory limit mid-campaign.
target:
- metric: Retained tritium inventory vs a reference diffusion-trapping code, held-out campaign schedules
  goal: Within 15%
- metric: Retention vs measured inventories from published tokamak campaigns
  goal: Within a factor of 1.5
- metric: Wall time for one full-campaign schedule, one laptop CPU
  goal: ≤ 5 min
compute: A full-campaign run is a one-dimensional diffusion problem with trapping, which runs in minutes on a laptop. Reference codes take longer.
starting_points:
- name: FESTIM
  url: https://github.com/festim-dev/FESTIM
  note: Open finite-element code for hydrogen isotope transport and trapping in materials.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Tritium is a fuel isotope, and some of it sticks inside the plasma-facing walls. Over a campaign, the amount trapped grows, and the fuel that is lost this way cannot be recovered easily. There is a limit on how much tritium can be held on site, so a campaign can be stopped early if the walls trap too much.

Retention depends on the material, its damage, its temperature, and the surface state. Diffusion-trapping codes capture it well, but they are run for individual cases, and planning needs many schedules.

This problem asks for a fast retention model that predicts the tritium inventory over a whole campaign. It must match a diffusion-trapping reference on held-out schedules, and it must give answers in minutes on a laptop.

## Why it matters

Tokamak operators and fuel-cycle planners must keep tritium inventories below limits. On day one, a team would run the model on the planned campaign schedules and find the schedules that reach the limit first.

## The benchmark

Status: **needed**.

Reference data are inventories from a reference diffusion-trapping code on public material parameter sets, and measured inventories from published tokamak campaigns. A held-out set of campaign schedules is generated with a fixed seed after the model is frozen, and each is checked against the reference code. Measured data are used only as a final check.

The harness reports inventory error, the factor against measurements and wall time on one laptop CPU.

## What exists today

Diffusion-trapping codes for hydrogen isotopes are accurate and open, and used in research. Campaign-scale models use simple trapping rules, and these can be off when the damage or the temperature changes. Honest status: the physics is known, but a fast campaign-scale model that is validated across several campaigns is not yet standard.

## Where to start

Set up a one-dimensional diffusion-trapping problem for a tungsten sample, using a published parameter set and a reference code such as FESTIM. Build a reduced model with a few trap populations, calibrated to the reference. Apply it to campaign schedules and compare with published inventories. Report how the error changes with damage and temperature.

## What counts

A model that meets the inventory target on held-out schedules and runs a campaign in five minutes on one laptop meets the goal. Partial credit goes to a model that matches the reference for one material or one temperature range only.
