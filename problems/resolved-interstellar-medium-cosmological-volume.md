---
id: resolved-interstellar-medium-cosmological-volume
title: A cosmological volume that resolves star-forming clouds
short: A simulation of a large box that resolves the individual clouds where stars form, instead of hiding them behind a rule.
field: cosmology
tags:
- interstellar-medium
- resolution
- star-formation
- gpu
- gas-physics
difficulty: 90
benchmark: needed
status: open
reviewed: false
unlocks: Star formation could be modelled from first principles in a full cosmological box, which would remove the main calibration step in galaxy simulations.
target:
- metric: Star formation efficiency of gas clouds at 1 pc resolution vs observed local clouds
  goal: within 0.2 dex
- metric: Gas mass in dense clouds vs a zoomed reference run at the same resolution, galaxies near 10¹¹ solar masses
  goal: ≤ 10% difference
- metric: Wall time for a 10 Mpc box to z = 0 at 1 pc gas resolution, 512 H100 GPUs
  goal: ≤ 30 days
compute: Hundreds of GPUs for each full run. Development uses zoomed boxes and smaller allocations.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars form in clouds that are a few parsecs across, and a whole galaxy holds millions of them. A cosmological simulation has cells that are far larger, so the clouds are hidden inside each cell. The rule that turns gas into stars is then a stand-in for physics the simulation cannot see.

Resolving the clouds would remove the need for that rule, but it needs cells a few parsecs in size across a volume that spans tens of millions of parsecs. The cost of the gas physics grows fast with resolution, and the number of cells becomes very large.

The ask: a method that resolves star-forming clouds in a 10 Mpc box, matches the efficiency of observed local clouds, and finishes a full run to z = 0 in a set time on 512 GPUs.

## Why it matters

Galaxy simulations that resolve star formation could test the rules that other models assume. On day one, a team would use a zoomed version of this method to check the star formation rule in a single galaxy.

## The benchmark

Status: **needed**.

Efficiency is compared with observed local clouds from published surveys. The zoomed reference is a run of the same method at the same resolution on a single galaxy. Test volumes use seeds chosen after the method is frozen. The harness reports the efficiency offset, the dense gas mass difference against the zoom reference, and the wall time on 512 H100 GPUs for the 10 Mpc box.

## What exists today

Zoomed simulations of single galaxies have resolved the cloud scale and reproduced some local properties. Full cosmological boxes at this resolution are beyond current routine use. Subgrid star formation rules are used in all large boxes, and their link to cloud physics is only partly tested. Few codes have been run at this scale outside a small number of large projects.

## Where to start

Begin with a zoomed galaxy at high resolution and measure the efficiency of its star-forming clouds against local observations. Find the resolution where the efficiency stops changing. Test the cost of the gas physics at that resolution and identify the most expensive terms. Extend to a larger volume in steps, checking the dense gas mass at each stage. Measure the time per step at each scale, and plan the full run from those numbers.

## What counts

A solution meets the target when the efficiency, dense gas and wall time lines are all met. Partial credit goes to a method that meets the efficiency line in a zoomed galaxy, or one that meets the dense gas line in a smaller volume.
