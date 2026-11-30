---
id: stellarator-field-line-tracing-gpu
title: GPU field-line tracing for stellarator field quality
short: A fast GPU tool that follows magnetic field lines to show where a stellarator field has islands and chaotic zones that leak particles.
field: plasma
tags:
- field lines
- stellarator
- gpu
- magnetic islands
- poincaré map
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: A designer could see the quality of a candidate field in minutes, rejecting shapes with bad islands before anyone spends time on coils.
target:
- metric: Island width and chaotic fraction vs a high-accuracy integrator, on fixed test fields
  goal: Within 2% of reference
- metric: Wall time for 10⁷ field-line steps, one H100 GPU
  goal: ≤ 60 s
- metric: Poincaré maps of published configurations, numerical match to reference, pass/fail
  goal: All benchmark maps match
compute: Tracing millions of field lines is embarrassingly parallel, so one GPU handles a full set in about a minute. Accuracy checks add a few CPU hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a stellarator, a magnetic field line that closes on itself after going around the torus is good. A field line that wanders across the surface is bad, because particles following it leak out. The map that shows which lines close and which wander is called a Poincaré map, and it is the simplest check on field quality.

Building that map means following many field lines for many turns, each step a small numerical integration. Errors in the integration can create fake islands or hide real ones, so the method must be accurate as well as fast.

This problem asks for a field-line tracing tool that runs on a GPU, produces the island and chaos measures accurately, and runs fast enough to check every candidate field as it is designed.

## Why it matters

Stellarator designers use Poincaré maps to check each candidate field before they spend time on coils or confinement studies. On day one, a team would trace a few hundred candidate fields and list the ones with large islands.

## The benchmark

Status: **needed**.

Reference data are maps and island widths computed with a high-accuracy integrator and very small steps on published stellarator fields. A held-out set of fields is generated with a fixed seed after the tool is frozen, and each is checked against the reference integrator at tight tolerance. The test includes fields with known resonant islands.

The harness reports the island and chaos error, and wall time on one H100 GPU.

## What exists today

Field-line tracing is well established on CPUs, and several open codes can produce Poincaré maps for stellarator fields. Their speed varies with the field and with the number of lines, and most are not built for large batches on a GPU. Honest status: the methods are known and accurate, but a batched GPU version that handles many candidate fields in one pass is not standard.

## Where to start

Write the field evaluation and the integration step for the GPU, and use an adaptive step with a strict error bound. Test on simple fields where island widths are known analytically. Then compare the maps and island widths against a slow CPU integrator on the published fields. Batch many field lines per GPU kernel, and check the chaos measure for convergence as the number of steps grows.

## What counts

A tool that meets the accuracy target, runs 10⁷ steps in under a minute on one H100 GPU, and matches all benchmark maps meets the goal. Partial credit goes to a tool that matches the maps on a CPU at the same accuracy, or runs the GPU case within a few minutes.
