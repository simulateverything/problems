---
id: gpu-linear-tearing-mode-eigensolver
title: GPU linear tearing mode eigensolver for resistive plasmas
short: A fast graphics-chip solver for the slow instability that opens magnetic islands in a fusion plasma, checked against a full resistive MHD code.
field: plasma
tags:
- tearing mode
- mhd
- eigenvalue
- gpu
- resistive
difficulty: 29
benchmark: needed
status: open
reviewed: false
unlocks: Tearing mode growth could be checked over a grid of plasma profiles in an afternoon, to pick out the risky ones for a full nonlinear run.
target:
- metric: Tearing mode growth rate vs NIMROD or M3D-C1 on benchmark profiles, relative difference
  goal: ≤ 3 %
- metric: Mode structure (eigenfunction) overlap with the reference, benchmark cases
  goal: ≥ 0.99
- metric: Wall time for one eigenvalue solve, one H100 GPU
  goal: ≤ 30 s
compute: One GPU for development and timing. Reference growth rates come from resistive MHD codes on a cluster.
starting_points:
- name: BOUT++
  url: https://github.com/boutproject/BOUT-dev
  note: A framework for fluid plasma codes, with linear eigenmode tools that can serve as a cross-check.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tearing mode is a slow instability in a plasma with a finite electrical resistance. It cuts and reconnects magnetic field lines, opening a chain of islands. Islands can grow large enough to wreck confinement, so the tearing growth rate is a key input to operating limits.

The linear version asks for the slowest growing mode and its structure, given the profiles of pressure and current. It is an eigenvalue problem on a grid that resolves a thin layer at the mode's resonant surface. The layer makes the matrix stiff and hard to solve accurately on a coarse grid.

The problem asks for a GPU eigensolver that finds the growth rate and structure, and matches a full resistive MHD code on benchmark profiles.

## Why it matters

Operators and MHD theorists use tearing growth rates to set safe pressure and current limits. On day one, a team could screen many profile shapes and send the risky ones to a nonlinear run.

## The benchmark

Status: **needed**.

The reference is the growth rate and eigenfunction from a full resistive MHD code on a set of benchmark cylindrical and toroidal profiles. A second set of profiles is generated after the solver is frozen and held out. The harness compares growth rates and eigenfunction overlaps on that set, and times one solve on one H100.

## What exists today

Linear resistive MHD codes solve this problem on CPUs and clusters, and they are well checked on standard profiles. Simplified asymptotic formulas give the growth rate in limiting regimes. A GPU eigensolver for the full resistive problem across a wide range of profiles is not established, and the thin resonant layer keeps the accuracy hard to guarantee on a coarse grid.

## Where to start

Start with a cylindrical profile that has an analytic growth rate, and reproduce it. Then move to a toroidal benchmark profile and compare with the reference. Use a grid that refines near the resonant surface. Profile the sparse solve, which usually dominates. Check the eigenfunction as well as the growth rate, since a correct rate with a wrong structure is a warning sign.

## What counts

A solver that meets the growth rate, structure and timing targets on the held-out profiles meets the problem. Partial credit goes to a correct solver for cylindrical profiles, or to one that matches the growth rate but not the eigenfunction.
