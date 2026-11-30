---
id: open-endf-processing-code
title: Open processing code for ENDF-format nuclear data
short: An open code that reads evaluated nuclear data files and turns them into the ready-to-use tables that transport and reactor codes need.
field: nuclear
tags:
- endf
- nuclear-data
- processing
- open-source
- cross-sections
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Groups could process a new library release with an open code that they can inspect and check, instead of relying on one closed pipeline.
target:
- metric: Processed cross sections vs. a reference processing code, all reactions in one library file for one nucleus, at 300 K
  goal: ≤ 10⁻⁶ relative
- metric: Wall time for processing one complete library file, one laptop CPU
  goal: ≤ 30 min
- metric: 'Test: output tables are read without change by two standard transport codes'
  goal: Pass
compute: 'Light: reading and interpolating tables, on a laptop CPU. Needs a library file and a reference processing code.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Evaluated nuclear data are stored in a standard text-based format that is hard to use directly. Before a transport or reactor code can use them, the data must be processed into tables at chosen temperatures and energy grids. This step, including the treatment of resonances and of Doppler broadening, is complex and is often done by a few closed tools. An open processing code would make the steps visible and easy to check. The problem asks for an open code that reads the standard format, produces processed tables that match a reference code to a tight tolerance, and writes them in formats that transport codes read.

## Why it matters

Reactor and shielding groups would use the code to produce their own nuclear data tables for simulations. On day one, a user processes one library file at a chosen temperature, and runs a transport calculation with the output.

## The benchmark

Status: **needed**.

Reference values are the processed cross sections from an established processing code for the same library file and temperatures. The benchmark fixes the library files and the temperatures before the freeze. A held-out set of library files, chosen by the benchmark keepers after the freeze, is used for the final check. The harness compares the processed values with the reference, times the processing on one laptop CPU, and tests that two transport codes read the output.

## What exists today

Established processing codes are widely used for standard nuclear data libraries, and they are accurate. Most are closed or are distributed with restrictions on their source, which makes them hard to inspect or extend. Open alternatives exist for parts of the processing, but a complete open code that matches the established ones is less common.

## Where to start

Start with a simple library file for one light nucleus, and read the cross sections and the energy grids. Reconstruct the point-wise cross sections at 0 K and compare with the reference. Add the resonance treatment and the Doppler broadening, checking the change at each step. Then process a full library file, time each step, and write the output in a documented format. Test that two transport codes read the tables.

## What counts

The target is met when the processed cross sections agree to 10⁻⁶ with the reference for the test file, processing fits the time limit, and two transport codes read the output. Partial credit goes to correct point-wise cross sections at 0 K for one nucleus, with the processing steps documented.
