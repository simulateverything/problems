---
id: hydride-structure-search-tc-tool
title: A high-pressure hydride structure search with a Tc estimate
short: A tool that searches for stable crystal structures of a hydride at high pressure and estimates the transition temperature of each one.
field: quantum-matter
tags:
- hydrides
- high-pressure
- crystal-structure-prediction
- critical-temperature
- superconductivity
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: High-pressure groups could look for new superconducting hydrides in a structured search, rather than testing a few guessed compositions.
target:
- metric: Recovery of the known stable structure of 5 held-out hydrides at their measured pressures, fraction found within the search budget
  goal: ≥ 80%
- metric: Estimated critical temperature of the recovered structures, against measured values, mean relative error
  goal: ≤ 20%
- metric: Wall time for a search over 1000 candidate structures for one composition, on one 64-core CPU node plus 8 H100 GPUs
  goal: ≤ 2 weeks
- metric: Licence
  goal: OSI-approved, builds from source
compute: Weeks of cluster time per composition. The search dominates the cost, and the Tc step is smaller.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional code that performs the energy and phonon calculations on each candidate.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hydrides under very high pressure can reach high transition temperatures, and the structures that form there are often not known in advance. Searching for the stable structure at a given composition and pressure means testing many candidate arrangements of atoms, each with a density functional calculation. The search is expensive, and the best candidates are often in a narrow energy window.

The transition temperature must then be estimated for each stable structure, which needs the electron-phonon data. Errors in the structure set the error in the temperature, and the search can miss the true structure if its budget is too small.

The task is to build a structure search tool for high-pressure hydrides that finds stable candidates at a given composition and pressure and estimates each one's transition temperature. It must recover the known structures of held-out hydrides within the budget.

## Why it matters

High-pressure experimentalists and theorists choosing which hydride to synthesise would use it on day one to see which structures are stable at the target pressure and how warm they might superconduct.

## The benchmark

Status: **needed**.

The reference is the known stable structure and measured transition temperature for 5 held-out hydrides at their measured pressures. The benchmark keepers choose these after the tool is frozen, and the reference structures come from the published literature. Reference hardware is one 64-core CPU node with 8 H100 GPUs. The harness reports the recovery rate, the temperature error and the search time.

## What exists today

Structure searches for hydrides at high pressure have found several phases that were later confirmed, and electron-phonon estimates have matched measured values for some. Searches are costly and depend on the search algorithm and budget. An open tool with a documented recovery rate on held-out hydrides is not standard.

## Where to start

Run a small search at the pressure of one well-known hydride, and check that the known structure appears among the lowest-energy candidates. Add the phonon and electron-phonon step for the top candidates and compare with the measured temperature. Increase the search budget and measure the recovery rate. Then run the held-out compositions with the same budget.

## What counts

Meets the target if the recovery, temperature and time lines hold on the held-out hydrides. Partial credit goes to recovery of one known hydride structure within the budget and to a temperature estimate within 20% for one recovered structure.
