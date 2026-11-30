---
id: continental-ambient-noise-pipeline
title: Continental ambient-noise tomography from years of data
short: A pipeline that turns years of background ground vibration recorded by seismic stations into maps of the crust and upper mantle.
field: earth
tags:
- ambient-noise
- tomography
- seismology
- surface-waves
- data-processing
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could update a continent-wide crustal map each time new station data arrives, and compare the crust under different regions with the same method.
target:
- metric: 'Accuracy: surface-wave phase velocity error against a trusted reference workflow on 500 withheld station pairs, periods 10 to 40 s, one 64-core CPU node'
  goal: ≥ 95 % within 0.05 km/s
- metric: Wall time to process 10 years of continuous data from 500 stations, one 64-core CPU node
  goal: ≤ 24 hours
- metric: Resolution test recovery of a known checkerboard pattern, one 64-core CPU node
  goal: RMS error ≤ 10 % of the anomaly
compute: Processing years of continuous data from hundreds of stations is a few days of CPU time for a careful pipeline. Each new region needs its own full run and a reference comparison.
starting_points:
- name: ObsPy
  url: https://github.com/obspy/obspy
  note: A Python toolkit for reading seismic data and computing cross-correlations, a common base for these workflows.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Even when no earthquake occurs, the ground vibrates constantly, mostly from ocean waves and weather. If you cross-correlate the recordings from two stations over a long time, the result looks like a wave travelling between them. From those correlations you can measure how fast surface waves travel between the stations at each period. Maps of those speeds reveal the structure of the crust and upper mantle, without waiting for earthquakes.

The work is repetitive and data-heavy. Every station pair needs careful cleaning of glitches and instrument noise, correlation over many days, and extraction of a dispersion curve. Small choices in cleaning change the result, and the tools that do this are often written for one study and hard to reuse.

The task is to build an open, reproducible pipeline that takes raw continuous data for a continent, produces dispersion measurements for each station pair, and inverts them into phase-velocity maps with error estimates. The pipeline must agree with a trusted reference workflow and run within a day on one node.

## Why it matters

Crustal geophysicists, geothermal explorers and groups mapping faults use these maps to find hot or weak zones in the crust. On day one, a group could compare the crust under two regions processed with the same settings, without rebuilding the processing chain by hand.

## The benchmark

Status: **needed**.

Continuous waveforms for a withheld set of 500 stations come from public archives such as the IRIS Data Management Center (https://www.iris.edu). Reference dispersion curves come from a trusted workflow run by the benchmark keepers on the same data, and the withheld pairs are chosen after the pipeline is frozen. The resolution test uses a synthetic checkerboard model with known anomalies. The harness reports agreement with the reference, wall time and checkerboard recovery on one 64-core CPU node.

## What exists today

Several research groups have published ambient-noise workflows, and open toolkits such as ObsPy supply the basic data handling. Most published maps come from bespoke scripts that are hard to rerun. Automated quality control and error estimates are improving, but a single open pipeline that handles new regions end to end with documented settings is not yet standard.

## Where to start

Start with one small network of about 20 stations and a documented cleaning recipe. Check each stage, from glitch removal to stacking, against the reference workflow on a few station pairs. Add the inversion next, and test it on the checkerboard model. Then scale to hundreds of stations, and measure wall time before adding extra quality-control steps.

## What counts

The agreement line and the wall-time line together earn full credit. Partial credit goes to a pipeline that matches the reference on a single network, or to one that passes the checkerboard test but misses the wall-time line.
