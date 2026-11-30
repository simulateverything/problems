---
id: gpu-lagrangian-radiation-hydro-port
title: GPU port of a 1D radiation-hydrodynamics implosion code
short: A GPU version of a fast one-dimensional code that models a fuel capsule being squeezed and heated by radiation, for quick design sweeps.
field: plasma
tags:
- inertial fusion
- radiation hydrodynamics
- gpu
- lagrangian
- implosion
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Capsule designers could run hundreds of one-dimensional implosions overnight on one GPU, and tune the drive before any expensive 2D or 3D run.
target:
- metric: Peak implosion velocity, stagnation pressure and neutron yield vs the reference CPU code, on benchmark capsules
  goal: Within 2%
- metric: Wall time for one benchmark implosion, one H100 GPU
  goal: ≤ 10 s
- metric: Runs the shared benchmark input set without manual edits, pass/fail
  goal: All cases run
compute: A one-dimensional implosion is a small calculation. The main cost is the design sweep, which needs hundreds of runs on one GPU.
starting_points:
- name: FLASH
  url: https://flash.rochester.edu
  note: Open multiphysics code with hydrodynamics and radiation options, useful as a reference for numerical choices.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In inertial fusion, a small capsule of fuel is squeezed by a shell that is heated and blown off by lasers or X-rays. The shell pushes the fuel inward, and if the compression is good enough the centre heats up and fusion starts. The design is very sensitive to the shape and timing of the drive.

Fast one-dimensional codes model the implosion as layers of material moving inward, with radiation carrying energy between them. Such codes are the workhorse of capsule design, but the best ones are old, closed or hard to run on modern hardware.

This problem asks for an open, GPU-accelerated version of a one-dimensional radiation-hydrodynamics implosion code. It must reproduce the reference results on the benchmark capsules to within a few percent, and it must run each implosion in seconds.

## Why it matters

Capsule design teams run thousands of one-dimensional implosions to set the drive shape and the fuel layers. On day one, a team would run a sweep of drive pulses overnight and select the twenty with the highest predicted yield for two-dimensional study.

## The benchmark

Status: **needed**.

Reference data are results from a reference one-dimensional CPU code on a public set of benchmark capsules and drive pulses, with settings fixed in the input files. A held-out set of capsules is generated with a fixed seed after the GPU code is frozen, and each one is checked against the reference code. The harness uses the same grid and time-step rules for both codes.

The harness reports the velocity, pressure and yield error and the wall time on one H100 GPU.

## What exists today

Several one-dimensional radiation-hydrodynamics codes are used in capsule design, but most are closed or run on CPUs, and open codes often lack the radiation physics that matters. Open multiphysics codes can run similar problems in two or three dimensions, but at much higher cost. Honest status: accurate one-dimensional capability is common in labs, but an open GPU version is not widely available.

## Where to start

Begin with a Lagrangian hydrodynamics solver in one dimension, and add a flux-limited diffusion model for radiation. Check each piece against analytic shock and Sedov-type tests. Then port the solver to the GPU, keeping the same grid and time-step rules, and compare each output with the CPU reference. Once the benchmark capsules agree, publish the input files and the comparison.

## What counts

A GPU code that meets the accuracy target on held-out capsules, runs one implosion in ten seconds or less on one H100 GPU, and runs the shared input set meets the goal. Partial credit goes to a code that matches the reference on the benchmark set but runs slower, or that runs without the radiation model on the simple cases.
