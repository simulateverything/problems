---
id: ostwald-ripening-population-balance-solver
title: A fast model of droplets growing at each other's expense
short: A computer model of small droplets shrinking and large droplets growing in an emulsion over time.
field: soft-matter
tags:
- ostwald-ripening
- emulsion
- population-balance
- coarsening
- solubility
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Emulsion makers could predict how the droplet size of a product will drift over its shelf life, and test a new ingredient mix before a long storage trial.
target:
- metric: Droplet size distribution at late times, against the classical Lifshitz-Slyozov-Wagner theory for the scaling limit, relative error on the mean radius growth
  goal: ≤ 5 %
- metric: Size distribution after 1000 time units, against a trusted finite-volume solution of the same population balance on 100 fresh random initial distributions
  goal: Within 2 % in every case
- metric: Wall time for 10 000 size bins over 1000 time units, one laptop CPU
  goal: ≤ 5 s
compute: A laptop CPU is enough. Each run takes seconds. The work is in the numerical scheme and in checking it against the reference.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In an emulsion, oil dissolves a little in the water around it. Small drops have a higher solubility than large ones, so molecules leave the small drops and collect on the large ones. Over time, the small drops disappear and the large ones grow. This is Ostwald ripening, and it is a main reason an emulsion slowly loses its planned droplet size.

The process is described by a population balance, an equation for how many drops of each size there are. The equation is simple, but the solution is sensitive to the way the size bins are set up, and small errors can make drops appear to grow or shrink wrongly. Some ingredients slow the process, and the amount of slowing depends on how the drops interact with the rest of the mixture.

The ask is a reusable population balance solver that takes a solubility law and an initial size distribution and returns the size distribution over time. It should match the classical scaling theory at late times and a trusted finite-volume reference on fresh starts.

## Why it matters

Food and personal-care chemists would use it on day one to predict how the droplet size of a product will change during storage, and to test whether an added ingredient slows the change enough to meet a shelf-life target.

## The benchmark

Status: **needed**.

The late-time check compares the mean radius growth with the Lifshitz-Slyozov-Wagner scaling law, which is exact in the long-time limit. The fresh-start check uses 100 random initial size distributions, generated after the solver is frozen, solved by a trusted finite-volume code on a fine grid. The harness reports the mean radius error, the distribution error, and the wall time on the reference laptop.

## What exists today

Population balance codes exist in process-engineering software, and the classical scaling theory is well known. These tools are often commercial or closed, and they are tuned to particular processes. Open, validated codes for Ostwald ripening with ingredient effects are rare, and the link between a measured solubility and the full distribution is often not checked.

## Where to start

Write the population balance on a logarithmic grid of droplet radii, with a flux set by the Gibbs-Thomson relation for the solubility. Use a conservative finite-volume scheme so that total oil is conserved. Check the late-time scaling first, then the fresh starts against the reference. Keep the solubility law as a separate function, so ingredient effects can be added later.

## What counts

A solver that meets all three lines earns full credit. Partial credit goes to a conservative solver that matches the scaling law but misses the fresh-start test, or to a correct solver that is accurate but slow.
