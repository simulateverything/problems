---
id: real-time-tddft-electron-dynamics-gpu
title: Real-time electron dynamics in molecules, on one GPU
short: Simulates how the electrons in a molecule respond to a laser pulse, step by step in time, fast enough to be useful on one graphics card.
field: chemistry
tags:
- real-time-tddft
- laser
- attosecond
- gpu
- electron-dynamics
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could model how a pulse of light drives electrons in a molecule, and test ideas for steering a reaction with light before running an experiment.
target:
- metric: Absorption peak positions from a short pulse vs frequency-domain TDDFT on a held-out set of molecules
  goal: ≤ 0.05 eV
- metric: Induced dipole after a 10 fs laser pulse, relative error vs a trusted real-time code, 50-atom molecule
  goal: ≤ 1%
- metric: Wall time for 10,000 time steps of a 50-atom molecule, one H100 GPU
  goal: ≤ 1 hour
compute: One trajectory needs many thousands of small time steps, each with a full electronic-structure update. Test runs should fit on one GPU.
starting_points:
- name: Octopus
  url: https://octopus-code.org
  note: Open-source real-time TDDFT code, a reference for what is already done.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A short laser pulse pushes the electrons of a molecule around. Following that motion in real time shows how light drives chemistry, such as charge moving to a new site or a bond beginning to break. It is a route to controlling reactions with light.

Real-time methods are much more costly than frequency-domain calculations, which give only spectra. Each time step needs an update of the electronic structure, and the steps must be small to keep the motion accurate.

The task is to write a real-time TDDFT code that runs well on one GPU, reproduces a trusted reference on pulse-driven responses, and stays accurate over long runs.

## Why it matters

Laser and attosecond researchers, and groups designing light-driven molecular switches, would use it on day one to test pulse shapes and predict the induced response before running an experiment. It is also a check on models used in the field.

## The benchmark

Status: **needed**.

Reference data come from frequency-domain TDDFT and from published real-time runs on molecules the code was not tuned on. The benchmark keepers hold out some molecules and pulse shapes. Dipole responses are compared against a trusted real-time code run on the same inputs. Speed is measured on one H100 GPU, and energy drift is checked on long runs.

## What exists today

Open real-time TDDFT codes exist and are used for light-driven dynamics. Many are built for CPU clusters or are limited to smaller systems, and GPU support is partial. Real-time runs are much slower than frequency-domain TDDFT when the goal is only a spectrum.

## Where to start

Start with a validated real-time TDDFT code and port its inner loops to the GPU one at a time, checking the dipole after each step. Use a small molecule first, and check energy conservation over long runs. Test time-step size and integrator choices. Only after the port matches the reference should you optimise. Record the numerical tolerance at each stage.

## What counts

Meets the target if the accuracy lines and the speed line hold on one H100 GPU. Partial credit goes to a faithful port that matches the reference but misses the speed target, or to a correct spectrum produced with a slower time integration.
