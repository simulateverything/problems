---
id: cellular-automaton-recrystallization-hot-rolling
title: Fast recrystallization model for hot-rolled steel
short: A quick model of how new, strain-free crystal grains spread through a steel plate during hot rolling, calibrated against lab tests.
field: materials
tags:
- recrystallization
- hot-rolling
- cellular-automaton
- steel
- microstructure
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Rolling mill engineers could pick a rolling schedule that gives the grain size they need, and check it on a laptop before a trial on the mill.
target:
- metric: Recrystallized fraction versus time for held-out rolling schedules, against measured values from laboratory tests
  goal: Error ≤ 5 percentage points
- metric: Mean grain size after recrystallization, against measured grain sizes for the same schedules
  goal: Within 10 %
- metric: Wall time for one schedule on a 1 mm² area, one laptop CPU
  goal: ≤ 1 minute
compute: A laptop is enough for one schedule. Calibration needs a set of measured schedules and a few hours of CPU time.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In hot rolling, steel is squeezed between rollers at high temperature. The grains become stretched and stored with energy. Between passes, new strain-free grains appear and spread through the metal, a process called recrystallization. The final grain size depends on how long the metal waits between passes, and that sets the strength and toughness of the plate.

Mean-field models of recrystallization give the average fraction well, but they cannot show how the grains are spread or how the grain size varies. A cellular automaton model shows the spatial pattern, but it must be calibrated against measured kinetics for each steel.

The ask is a fast cellular automaton that takes a rolling schedule and a steel grade, returns the recrystallized fraction over time and the grain size, and is calibrated on a set of measured schedules that it does not see during fitting.

## Why it matters

Rolling mill metallurgists would use it on day one. They would set a planned schedule, see the grain size it gives, and change the waiting time between passes to reach the target before a trial rolling run.

## The benchmark

Status: **needed**.

Reference data are measured recrystallized fractions and grain sizes from published laboratory tests on hot-rolled steel samples, with schedules listed. The benchmark keepers hold back a held-out set of schedules for one steel grade, which is not released. The harness reports the fraction error, the grain size error on the held-out set, and the time on one laptop CPU.

## What exists today

Mean-field recrystallization models, such as those based on the Avrami form, are fast and fit measured kinetics well for one steel at a time. Cellular automaton and phase-field models capture the spatial pattern, but they are slow and need detailed inputs. No open general tool is known to me that gives both fraction and grain size for many schedules with a fast run.

## Where to start

Write a cellular automaton with a nucleation and growth rule, and calibrate its rates against the fraction curves for one steel grade. Check that the mean-field limit reproduces the Avrami form. Then hold out one set of schedules and test the fraction and grain size. Keep the schedule as a plain input file with temperatures and times, so that users can run their own schedules.

## What counts

Meeting the target needs the fraction error, the grain size error on held-out schedules and the run time together. Partial results are a model that recovers the mean-field form, and one that matches held-out fraction curves for one steel.
