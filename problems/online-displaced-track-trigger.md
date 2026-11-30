---
id: online-displaced-track-trigger
title: A real-time trigger that finds tracks from long-lived particles
short: Some particles fly a measurable distance before they decay, and this tool finds their tracks fast enough to keep those events during data taking.
field: particle
tags:
- trigger
- displaced tracks
- long-lived particles
- tracking
- real time
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Searches for long-lived particles could record their events directly, instead of depending on rare triggers that miss most of them.
target:
- metric: Efficiency for tracks from displaced decays of 10 cm transverse distance, with transverse momentum above 2 GeV, in simulated events with 200 pileup vertices
  goal: ≥ 80 %
- metric: Fake-track rate per event for the same selection, against the offline reconstruction on fresh simulated events
  goal: ≤ 10 per event
- metric: Latency for one event, on one H100 GPU, including data transfer
  goal: ≤ 100 ms
compute: A GPU cluster for testing, large simulated samples of displaced decays and pileup, and access to the detector geometry. An attempt is many months of work by a team.
starting_points:
- name: Acts
  url: https://github.com/acts-project/acts
  note: Open tracking software with displaced-track reconstruction that a trigger version could be compared against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some heavy particles can live long enough to fly several millimetres or centimetres before decaying. Their decay products do not point back to the collision point, so standard triggers that require tracks from the centre of the detector miss them. Long-lived particles are a key target of many searches, and the events in which they appear are easily thrown away.

Finding displaced tracks needs the full tracking chain, which is slow, and a trigger has only a short time per event. A cheaper search that uses only the inner layers can be fast, but it is less efficient and produces more fake tracks. At high pileup, the number of fake tracks rises quickly.

The task is to build a trigger-level tracking method that finds displaced tracks with high efficiency and few fake tracks, within the time budget of an online system.

## Why it matters

Search physicists who look for long-lived particles would use the trigger to keep these events. On day one, a trigger group could run the method on simulated displaced decays and compare its efficiency with the current trigger.

## The benchmark

Status: **needed**.

Simulated events with displaced decays at several distances are generated with pileup, and the sample is generated after the code is frozen. The harness compares the trigger tracks with the offline tracks and the generator truth, and reports the efficiency, fake rate and latency.

Latency is measured on one NVIDIA H100 GPU with data transfer included.

## What exists today

Some experiments have triggers for displaced tracks that use track seeds in the inner layers, and they work for their target signals. Their efficiency falls at high pileup and for tracks that decay far from the collision point. A general displaced-track trigger that meets the efficiency and fake-rate goals within the latency budget is not yet established.

## Where to start

Generate simulated displaced decays at several distances, with and without pileup, and measure the efficiency of a standard inner-layer seed trigger. Then extend the seeding to the outer layers, and check how the fake rate changes. Use a fast fit to reject fakes, and tune the selection at a fixed latency. Test the trigger on events with different pileup levels and on a sample generated after the code is frozen.

## What counts

A solution meets the target if its efficiency, fake rate and latency all meet the goals. Partial credit is given for a trigger that meets the latency goal and is efficient for displaced decays at one distance, with the results at other distances reported.
