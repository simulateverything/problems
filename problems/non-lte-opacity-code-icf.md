---
id: non-lte-opacity-code-icf
title: Fast non-equilibrium opacity code for capsule radiation
short: A fast code that computes how opaque hot dense matter is to X-rays, for radiation transport in fusion capsules.
field: plasma
tags:
- opacity
- non-lte
- radiation transport
- atomic physics
- inertial fusion
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Radiation transport in capsule codes could use accurate opacities for each shot, instead of tables tuned to past experiments.
target:
- metric: Opacity at photon energies in the drive band vs a detailed atomic-kinetics reference, held-out plasma states
  goal: Within 15%
- metric: Predicted transmission through a measured sample vs published experiment, published campaigns
  goal: Within 10% of measured
- metric: Wall time for one table of 10⁴ plasma states, one 32-core CPU node
  goal: ≤ 1 hour
compute: A detailed atomic-kinetics reference for one state takes minutes on a CPU node. A fast code should produce a full table in about an hour.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Capsule codes move X-rays through the hot plasma, and the rate at which the plasma absorbs and emits them depends on its opacity. Opacity depends on which atomic levels are populated, and in fast-changing plasmas these levels are not in equilibrium.

Detailed atomic-kinetics codes give accurate values, but they are slow, and a capsule simulation needs values across many plasma states. Standard tables assume equilibrium or are tuned to a few materials, and they can be off when the plasma changes quickly.

This problem asks for a fast, open opacity code that handles non-equilibrium populations, produces tables for many states, and matches detailed atomic-kinetics results and measured transmission on published experiments.

## Why it matters

Radiation transport teams in capsule design depend on opacity values for every material and state. On day one, a team would generate a new table for a shell material and check it against the transmission measurements from its last campaign.

## The benchmark

Status: **needed**.

Reference data are opacities from detailed atomic-kinetics calculations on a public set of plasma states, and transmissions from published experiments. A held-out set of plasma states is generated with a fixed seed after the code is frozen, and each one is checked against the detailed reference. Experimental transmission is used only as a final check.

The harness reports opacity error, transmission error and table time on one 32-core CPU node.

## What exists today

Detailed atomic-kinetics codes are accurate, and table generators exist for equilibrium and some non-equilibrium cases. Many capsule codes use pre-computed tables that were calibrated to particular experiments. Honest status: accurate detailed codes are slow, and fast tables can be off for transient or mixed plasmas.

## Where to start

Start with a collisional-radiative model for a single element, and check it against detailed reference results for simple cases. Add non-equilibrium rate equations and an efficient way to sample plasma states. Build a table generator that produces opacities on a grid of densities and temperatures. Test on held-out states, and report which conditions give the largest error.

## What counts

A code that meets the opacity and transmission targets on held-out states and generates a table in one hour on one CPU node meets the goal. Partial credit goes to a code that matches the detailed reference for one element only, or that produces tables but not the transmission target.
