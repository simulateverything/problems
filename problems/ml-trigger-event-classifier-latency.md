---
id: ml-trigger-event-classifier-latency
title: A machine-learning trigger that classifies events within a fixed latency
short: This tool uses a trained neural network to decide in a few milliseconds whether a collision event contains the physics that a search is looking for.
field: particle
tags:
- trigger
- machine learning
- event classification
- latency
- real time
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Searches could use a trained event selection in the trigger itself, which would keep events that simple cut-based triggers discard.
target:
- metric: Signal efficiency at a background rejection that keeps the output rate at the trigger budget, on held-out simulated events generated after the code is frozen
  goal: ≥ the benchmark cut-based trigger's efficiency, plus 10 % relative
- metric: Inference latency for one event on one FPGA hardware board of the kind used in trigger systems, including input and output
  goal: ≤ 1 ms
- metric: Agreement of the trained model's output with its firmware implementation, measured as the fraction of events whose score differs by less than 10⁻³
  goal: ≥ 99.9 %
compute: A GPU for training, a set of simulated events for each signal and background process, and an FPGA board for the firmware test. An attempt is a few months of work.
starting_points:
- name: hls4ml
  url: https://github.com/fastmachinelearning/hls4ml
  note: Converts trained neural networks into FPGA firmware, the step that makes a fixed-latency model possible.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A trigger has to choose which events to keep, and it has to do so within a microsecond to a few milliseconds, depending on the system. Current triggers use simple cuts on physics objects, such as the energy of an electron or the number of jets. These are fast and reliable, but they discard many events that a more complex selection could keep.

A neural network can use the full information of an event, and it can be trained on the signal and background of a search. Its output must be computed in a fixed time, and the trained model must then run in firmware with the same answers as the software. Models that are accurate are often too large for the time budget, and cutting them down loses efficiency.

The task is to train an event classifier for a benchmark search, and to implement it in firmware with a fixed latency, so that it beats the cut-based trigger at the same output rate.

## Why it matters

Trigger teams and search groups use classifiers like this to choose the events they record. On day one, a team could run the classifier on its simulated events and compare the signal efficiency at the trigger rate with its current selection.

## The benchmark

Status: **needed**.

The benchmark is a set of simulated signal and background events for a fixed search, generated after the code is frozen. The harness reports the signal efficiency at the output rate of the benchmark cut-based trigger, the latency measured on one FPGA board, and the agreement between the software and firmware scores.

## What exists today

Machine-learning selections run in some triggers for specific objects, such as jet tagging, and they have been implemented in firmware for small models. Full-event classifiers with a fixed latency and a documented firmware check are not yet common. Their efficiency gain over cut-based triggers depends strongly on the search.

## Where to start

Choose one benchmark search and build a simulated sample of its signal and background. Train a small network on high-level event variables, and measure its efficiency at the benchmark rate. Then reduce the network size until it fits the latency budget, and convert it to firmware with the same precision in software and hardware. Check the agreement of the scores on a test set, and repeat the efficiency measurement on a sample generated after the code is frozen.

## What counts

A solution meets the target if its signal efficiency beats the benchmark by 10 % relative, its latency is at most 1 ms, and its firmware agrees with the software model. Partial credit is given for a firmware model that meets the latency goal and matches the cut-based trigger's efficiency.
