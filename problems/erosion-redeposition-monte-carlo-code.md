---
id: erosion-redeposition-monte-carlo-code
title: Open code for wall erosion and redeposition
short: An open simulation that tracks eroded wall atoms as they are carried through the plasma edge and land again, so wall lifetime can be predicted.
field: plasma
tags:
- erosion
- redeposition
- monte carlo
- plasma-wall
- wall lifetime
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Wall designers could predict where tiles erode and where the eroded material lands, before any campaign.
target:
- metric: Net erosion and redeposition patterns vs measured tile data from published tokamak campaigns
  goal: Within 25% of measured
- metric: Eroded-particle transport fractions vs a reference code on benchmark geometries
  goal: Within 10%
- metric: Wall time for one 10⁶-particle run, one 32-core CPU node
  goal: ≤ 2 hours
compute: Tracking millions of particles through a three-dimensional edge field takes hours on a CPU node. Scans over many plasma states need a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Plasma-facing walls lose atoms to erosion. The atoms are ionized, carried by the plasma edge flows, and may land somewhere else on the wall. Where they land decides both the wall lifetime and the buildup of mixed layers that trap fuel.

Monte Carlo codes follow each eroded particle through the edge, including its ionization, its drift and its chance of re-entering the surface. They are accurate when the edge plasma is well known, but they are costly, and their results depend strongly on the input plasma.

This problem asks for an open Monte Carlo erosion code. It must reproduce measured erosion and redeposition patterns from published tokamak campaigns, match a reference code on transport fractions, and run a million particles in a few hours on one node.

## Why it matters

Fusion wall and divertor teams need erosion maps to plan tile replacement and fuel retention. On day one, a team would run the code on a new tile geometry and compare the predicted redeposition zones with the measured ones from its last campaign.

## The benchmark

Status: **needed**.

Reference data are measured erosion and deposition from published tokamak tile campaigns, and transport fractions from a reference code on public benchmark geometries. A held-out set of geometries is generated with a fixed seed after the code is frozen, and each is checked against the reference code on the same inputs. Measured tile data are used only as a final check.

The harness reports erosion-pattern error, transport error and wall time on one 32-core CPU node.

## What exists today

Erosion Monte Carlo codes are used in several laboratories, and most are not open. Their results are sensitive to the edge plasma inputs, which are often uncertain. Honest status: the method is well developed, but an open code that is validated against several campaigns with stated uncertainties is not yet standard.

## Where to start

Begin with a simple sputtering and ionization model on a flat tile, and check the transport of eroded particles against analytic cases. Add the three-dimensional edge field from a public input and test on benchmark geometries. Validate against one published campaign first, then the others. Report how much the results change with the edge plasma inputs.

## What counts

A code that meets the erosion pattern target on held-out campaigns and the transport target on benchmark geometries, in two hours on one node, meets the goal. Partial credit goes to a code that matches the transport fractions on benchmark geometries without the measured comparison.
