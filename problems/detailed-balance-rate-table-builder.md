---
id: detailed-balance-rate-table-builder
title: A rate table builder that keeps forward and reverse reactions consistent
short: A tool that computes thermal reaction rates for a grid of isotopes and temperatures, checking that each forward rate and its reverse agree.
field: nuclear
tags:
- reaction-rates
- detailed-balance
- nucleosynthesis
- tables
- thermonuclear
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Network users would get one rate library in which forward and reverse reactions are consistent at every temperature, so that equilibrium behaviour in their models is right.
target:
- metric: Forward and reverse rate ratio vs the detailed balance value, for 200 reactions at 20 temperatures, worst case relative error
  goal: ≤ 1 %
- metric: Thermally averaged neutron-capture rates vs a reference library on 50 fresh reactions, mean relative error
  goal: ≤ 20 %
- metric: Wall time to build the full table for 2000 reactions on 20 temperatures, one 64-core CPU node
  goal: ≤ 48 h
- metric: Interpolation error between table points vs direct calculation at 100 fresh temperatures, maximum
  goal: ≤ 0.5 %
compute: Nuclear level data and reaction cross sections for thousands of reactions, each averaged over temperature. Mostly CPU work, days of runtime on a large node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Network calculations need a rate for every reaction and its reverse at every temperature. The reverse rate, for example a photodisintegration, follows from the forward rate and the energy levels of the nuclei. If the two are computed separately, they can disagree, and a network run can then settle into the wrong balance of isotopes. The ask is an open tool that builds one table for many reactions, enforces detailed balance, and interpolates the table accurately between grid points. It should document each input, and it should be checked on fresh reactions against an established reference library.

## Why it matters

Stellar modellers and nuclear data groups use these tables in every network run. On day one, a user loads the table into a supernova or X-ray burst model and trusts that the forward and reverse rates agree.

## The benchmark

Status: **needed**.

Reference data are existing evaluated rate libraries and measured cross sections for the same reactions, used as a comparator. Fifty reactions form a blind, held-out set kept by benchmark keepers, and the author never sees their reference rates. The harness checks detailed balance on all reactions, compares the fresh rates to the reference, and times the full build on one 64-core CPU node.

## What exists today

Several established rate libraries exist for astrophysical networks, and they include forward and reverse rates for many reactions. Their consistency has been checked by hand for specific reactions. A reproducible builder that enforces the balance and reports interpolation error for each table is less common.

## Where to start

Start with a small set of reactions around one element group, where forward and reverse rates are both known. Write the reverse rate from the forward rate and the level data, and check the balance at ten temperatures. Then add more reactions. Set up an interpolation grid, and measure the error against direct calculation at fresh temperatures. Keep a log of each input so that a user can trace any rate.

## What counts

Meeting the target means passing all four lines. Partial credit goes to a builder that enforces detailed balance for every reaction in a small set, with a documented interpolation error.
