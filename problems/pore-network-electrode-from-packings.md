---
id: pore-network-electrode-from-packings
title: Pore-network model of an electrode built from particle packings
short: A fast simplified model of an electrode's pore network that predicts how much charge it holds at high charge rates.
field: energy
tags:
- pore network
- electrodes
- rate capability
- particle packing
- transport
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Electrode designers could screen particle size and porosity choices across thousands of virtual electrodes before running any slower model or cell test.
target:
- metric: Discharge capacity at 1C and 5C per electrode, compared with a continuum electrode model solved on the same geometry; mean relative error
  goal: ≤ 5%
- metric: Rate-capability ratio (5C capacity divided by 0.2C capacity) compared with a resolved particle-scale simulation on 10 held-out packings; mean absolute error
  goal: ≤ 0.05
- metric: Wall time for one network of 2 million pores, one 16-core CPU node
  goal: ≤ 2 min
compute: A few CPU-weeks to build the packing-to-network mapping and test it. Each network run needs a few gigabytes of memory and a few minutes of CPU time.
starting_points:
- name: OpenPNM
  url: https://github.com/PMEAL/OpenPNM
  note: Open Python framework for building and solving pore-network models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A battery electrode can be pictured as a network of pores, with narrow throats joining them, through which lithium ions must pass. Full simulations that resolve every particle are accurate but take far too long to run across many designs. Simplified pore-network models, which replace the real pore space with a graph of pores and throats, are much faster, but it is not clear how well they capture charge transport at high rates.

The problem is to build a pore-network model directly from a particle packing or a segmented scan. The model should turn each throat into a transport resistance and each pore into a capacity, and then predict how much capacity the electrode delivers at a given charge rate.

A working tool would let designers screen thousands of electrode options in a day, and would show where the simplified picture fails.

## Why it matters

Electrode engineers use screening models to choose particle sizes, binder content and coating thickness. On day one, a team would generate a few hundred candidate packings, rank them by predicted high-rate capacity, and send only the top ten to slower simulations or cell tests.

## The benchmark

Status: **needed**.

Reference values come from a continuum electrode model and from resolved particle-scale transport simulations, both run on the same generated packings using a fixed, documented open packing code. Ten packings are held out and never used to build the mapping. The harness reports capacity error at 1C and 5C and rate-capability error on this held-out set, and measures run time on one 16-core CPU node.

## What exists today

Pore-network models are widely used in porous-media research and have been adapted to battery electrodes, and open frameworks exist for building them. Their accuracy for electrodes depends heavily on how throat sizes and resistances are assigned from the geometry. Published comparisons show agreement that is good in some regimes and poor at high rates, so the mapping from packing to network remains the weak point.

## Where to start

Start from a packing generator and extract pores and throats with a standard watershed-style method. Calibrate the throat resistance against a resolved transport solution on a few small packings, then test on held-out packings. Check whether a simple correction for particle contact points improves high-rate accuracy. Keep a table of where the model fails, since those cases tell you which physical effect is missing.

## What counts

A submission meets the target if all three lines are met on the held-out packings. Partial credit goes to a model that meets the accuracy lines at low rates only, and to a documented mapping rule that others can rerun on new packings.
