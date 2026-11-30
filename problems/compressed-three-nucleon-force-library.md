---
id: compressed-three-nucleon-force-library
title: Compressed storage for three-nucleon force matrices
short: A library that shrinks the very large table of forces among three nucleons, so that big nuclear calculations fit in computer memory.
field: nuclear
tags:
- three-nucleon-force
- memory
- compression
- ab-initio
- nuclear-structure
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Calculations for heavier nuclei could run on one node instead of a cluster, which makes scans across the chart practical.
target:
- metric: Reconstruction error of three-nucleon matrix elements vs. uncompressed values, all stored entries
  goal: ≤ 10⁻⁶ relative
- metric: Memory for the three-nucleon table, model space with 14 major shells, one 64-core CPU node
  goal: ≤ 25% of uncompressed size
- metric: Ground-state energy shift in a medium-mass test nucleus vs. an uncompressed run, same node
  goal: ≤ 0.1 MeV
compute: A few hours of CPU time per interaction and model space, to build and test the compressed table. Needs one 64-core CPU node with a large memory.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Modern ab initio calculations need the forces among three nucleons, and these forces are stored as a very large table of numbers. For medium and heavy nuclei the table can be too big for the memory of one computer node. Codes then either cut the model space short or spread the table across many machines. Many of the entries are zero, or repeat in patterns that can be exploited. The problem asks for a library that stores the table in compressed form, rebuilds the entries a many-body code needs on the fly, and keeps the error far below the uncertainty of the interaction itself. It should read the standard formats that open codes already use, so that users do not have to change their pipelines.

## Why it matters

Groups that run ab initio codes on shared clusters would use it to fit larger model spaces and to run more interactions per project. On day one, a user loads an existing interaction file, compresses it, and reruns a calculation that used to exceed the memory of the node.

## The benchmark

Status: **needed**.

Reference values are the uncompressed three-nucleon matrix elements, produced by an established code for the same interaction and model space. The harness compares every retained entry, then reruns a set of test nuclei with and without compression. Some test model spaces are fixed in advance. A held-out set of interactions and model-space sizes is chosen by the benchmark keepers after the library is frozen. The harness records peak memory and wall time on one 64-core CPU node.

## What exists today

Several open many-body codes already store three-nucleon forces in reduced form. They usually keep only the terms that matter for a given model space, or use symmetries to skip repeated entries. These tricks work but are specific to one code, and they are rarely packaged as general libraries. There is no widely used, code-independent compressed format with a measured error budget. Many users shrink the model space instead of compressing, which limits what they can say about heavy nuclei.

## Where to start

Start by writing a reader for one standard interaction file, then compute the full table and measure its size and how many entries are zero or repeated. Try a simple blocking scheme that groups entries by quantum numbers. Then add a factorization step with a tight tolerance, and check the error on every entry. Test on small model spaces, where the full calculation is cheap, and only then scale up. Keep decompression fast, since it runs inside the inner loop of the solver. Publish the format together with its error statistics, so other codes can reuse it.

## What counts

The target is met when the compressed table fits the memory limit, the reconstruction error and energy shift are within the goals, and the library runs on the benchmark node. Partial credit goes to a correct reader and exact compression for one interaction, or to a compressed format that meets the error goal on the light test nuclei only.
