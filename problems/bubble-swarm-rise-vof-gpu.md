---
id: bubble-swarm-rise-vof-gpu
title: A GPU simulator for many rising bubbles in water
short: A computer model of many gas bubbles rising through a liquid together, which sets how much gas the liquid holds.
field: soft-matter
tags:
- bubbles
- bubble-swarm
- volume-of-fluid
- gpu
- two-phase-flow
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Designers of bubble columns and aerated reactors could check gas holdup and mixing for a new layout before building a pilot plant.
target:
- metric: Terminal rise velocity of a single bubble, against the Clift-Grace-Weber correlation and published measurements, relative error over 20 cases
  goal: ≤ 5 %
- metric: Gas holdup of a bubble swarm, against published column measurements on 10 held-out gas flow rates
  goal: Within 15 % in every case
- metric: Wall time for a 10 million cell column over 60 seconds of physical time, one H100 GPU
  goal: ≤ 24 h
compute: One H100 GPU for each run, with several runs per column design. Large columns need a multi-GPU node for the largest cases.
starting_points:
- name: Basilisk
  url: http://basilisk.fr
  note: An adaptive two-phase solver that can simulate single bubbles and small swarms, and a useful reference for interface handling.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A bubble column is a tall tank where gas is bubbled through liquid. Such columns are used to mix, react and clean liquids. How much gas the liquid holds, called the gas holdup, and how the liquid moves around the bubbles set the performance. These depend on bubble size, bubble shape and the way bubbles push each other.

Simulating many bubbles with a sharp interface is costly. Each bubble needs many grid cells to keep its shape, and interactions between bubbles are long-range in the flow. Simpler models treat the bubbles as points with a drag law, which is fast but loses the detail of shape and wake. Gas holdup is also sensitive to bubble size, which depends on how the gas is injected.

The ask is a GPU volume-of-fluid simulator that resolves bubbles in a column and returns gas holdup and liquid velocity. It should reproduce the rise of a single bubble and match published holdup on held-out gas flow rates.

## Why it matters

Chemical and biochemical engineers would use it on day one to check whether a column design gives enough gas holdup and mixing. This shortens the design loop, which otherwise depends on pilot columns.

## The benchmark

Status: **needed**.

The single-bubble check uses 20 cases against the Clift-Grace-Weber correlation and published rise measurements. The swarm check compares gas holdup with published column data at 10 held-out gas flow rates, not used when the code was tuned. The harness reports the rise velocity error, the holdup error and the wall time on one reference H100 GPU. Cases where the swarm settles into a state that is not comparable are reported separately.

## What exists today

Volume-of-fluid and front-tracking codes can simulate single bubbles accurately, and a few groups have run small swarms. Point-bubble models with drag laws are fast and widely used in industry, but they are less accurate near the bubble surface. Few open GPU codes handle swarms of many bubbles with a validated holdup check.

## Where to start

Start with a volume-of-fluid solver for one bubble, and check its terminal velocity against the correlation. Add a second bubble and check the wake interaction. Then increase the number of bubbles and compare holdup with the published column data, keeping the held-out flow rates separate. Use adaptive refinement near the bubbles to keep the cost in check.

## What counts

A solver that meets all three lines earns full credit. Partial credit goes to a single-bubble solver that meets the first line, or to a swarm solver that matches the holdup but is too slow to meet the timing line.
