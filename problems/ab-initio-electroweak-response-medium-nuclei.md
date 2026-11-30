---
id: ab-initio-electroweak-response-medium-nuclei
title: Ab initio electroweak response functions for medium nuclei
short: A method that computes how medium-mass nuclei respond to electron and neutrino probes, starting from the forces.
field: nuclear
tags:
- electroweak
- response-functions
- ab-initio
- electron-scattering
- neutrino-nucleus
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Electron and neutrino scattering experiments could be read with nuclear inputs that come from the forces, rather than from simpler models.
target:
- metric: Electron-scattering response vs. measured cross sections, nuclei with A = 4 to 16, same interaction, quasi-elastic peak position
  goal: ≤ 5% relative
- metric: Wall time for one response function at a fixed momentum transfer, A = 16, one 64-core CPU node
  goal: ≤ 24 hours
- metric: 'Sum rule check: response integrated over energy vs. exact value, all test cases'
  goal: ≤ 1%
compute: Solves of large linear systems for each momentum transfer, on a CPU node. Needs a ground-state solver and a current operator that is consistent with the interaction.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a nucleus absorbs a photon, an electron or a neutrino, its response depends on how the nucleons move inside it. Those responses are needed to interpret scattering experiments and to predict neutrino-nucleus cross sections. Computing them from the forces requires the ground state and the excited states together. The currents must also be treated consistently with the forces. Existing ab initio work covers light nuclei and a few medium ones, while simpler models are used more widely. The problem asks for a method that computes response functions for medium nuclei with controlled error, checks sum rules, and compares with electron scattering data.

## Why it matters

Physicists analysing neutrino and electron scattering data use nuclear responses as inputs. On day one, a user computes a response at several momentum transfers for a target nucleus and compares it with a data set.

## The benchmark

Status: **needed**.

Reference values are published electron-scattering measurements for nuclei with mass numbers 4 to 16, and exact sum rules that the response must satisfy. For the lightest nuclei, an established calculation with the same interaction serves as a second check. The benchmark fixes the test momenta and nuclei before the freeze. A held-out set of momenta, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports peak position error, sum rule violation, and wall time on one 64-core CPU node.

## What exists today

Ab initio response calculations have been done for light nuclei and some medium ones, using Green's function and related methods. They reproduce several electron-scattering features well. For medium and heavy nuclei the calculations are costly and approximate. Neutrino cross sections are usually taken from phenomenological or mean-field models. Open tools for the full response are scarce, and the consistency between current operators and interactions is hard to check.

## Where to start

Start with a helium-4 response in a simple model space, and check the sum rule for the response integral. Add the transition densities from a ground-state solver, and test the response at one momentum transfer against data. Extend the method to a few-body model space for lithium or carbon, and track how the error changes with the basis size. Only then try a medium nucleus. Use the sum rules to flag runs that need more basis states.

## What counts

The target is met when the electron-scattering response matches data within 5% for the test nuclei, the A = 16 run meets the time limit, and the sum rules hold within 1%. Partial credit goes to correct helium-4 results and sum rules on light nuclei only.
