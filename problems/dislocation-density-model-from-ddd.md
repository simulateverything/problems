---
id: dislocation-density-model-from-ddd
title: A fast flow-stress model trained on dislocation simulations
short: A quick model that predicts how hard a metal resists bending, built from detailed runs that follow every dislocation.
field: mechanics
tags:
- dislocations
- flow stress
- work hardening
- dislocation density
- reduced model
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could estimate how a metal part hardens during forming in seconds, without running a slow dislocation simulation for each new alloy or temperature.
target:
- metric: Flow stress error against discrete dislocation dynamics runs at 10 held-out loading conditions, relative error
  goal: ≤ 10 %
- metric: Work-hardening curve shape error (stress vs strain up to 5 % plastic strain) against DDD, held-out cases
  goal: ≤ 15 % at every strain point
- metric: Wall time for one full stress-strain curve, one 64-core CPU node
  goal: ≤ 1 s
compute: Generating training data needs a few hundred discrete dislocation runs, each taking hours on a CPU cluster. Fitting and evaluating the reduced model then needs only a laptop.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: A widely used molecular dynamics code that can be used to check dislocation properties on small cells.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metal bends because line-shaped defects called dislocations move through it. As they move, they multiply and tangle, and the metal becomes harder to bend. This is called work hardening.

The detailed way to predict this is discrete dislocation dynamics. It tracks each dislocation line as a curve in a small block of metal and computes how the lines push and pull on each other. These runs are accurate but slow, so they cannot be used to design a part or screen many alloys.

The task is to build a reduced model. It should track an average measure of dislocation density, such as a few state variables, and predict the full stress-strain curve. The model's rate laws and coefficients should be fitted to detailed runs, and the fitted model must then predict cases it has not seen.

## Why it matters

Metal forming engineers and designers of sheet metal parts use hardening curves to predict springback and cracking. They would feed a curve from such a model into a forming simulation on the same day.

## The benchmark

Status: **needed**.

Reference data come from discrete dislocation dynamics runs of a single crystal or small polycrystal under a fixed set of loading conditions, with strain rate and temperature varied. Keep about 10 loading conditions out of the fit, and freeze the fitting procedure before the held-out runs are generated.

The harness compares flow stress and hardening curves against the held-out DDD results, and times one full curve on a 64-core CPU node.

## What exists today

Classical dislocation-density models, such as Kocks-Mecking-type equations, are fast and widely used. They are usually fitted by hand to one material, and their accuracy for new loading paths or temperatures is only moderate. Recent work has tried to fit them to detailed simulations, but results vary a lot between materials and the fits do not always transfer.

## Where to start

Start with a published dislocation-density model and fit its coefficients to a small set of DDD runs. Use a simple optimizer with a held-out loading path. Then add one state variable at a time, such as a separate density for mobile and immobile dislocations, and check whether the held-out error drops. Test the fitted model on a loading path it has not seen, such as a change of strain path after pre-straining. Report where it fails so the next step is clear.

## What counts

A model that meets all three target lines counts as a full solution. Partial credit is given for a model that meets the flow-stress target on held-out loading conditions, or that meets the speed target while staying within 25 % error.
