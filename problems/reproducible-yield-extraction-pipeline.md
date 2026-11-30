---
id: reproducible-yield-extraction-pipeline
title: A shared pipeline for extracting isotope yields from simulation output
short: A common, tested tool that reads output from different nucleosynthesis simulations and reports their isotope yields in one format.
field: astrophysics
tags:
- isotope yields
- reproducibility
- nucleosynthesis
- simulation output
- software
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Groups could compare yields from different codes without rewriting analysis scripts, and published yield tables would be reproducible from the raw output.
target:
- metric: Agreement of extracted yields with the values published by the original authors, for a set of published runs, relative difference in total ejected mass per species
  goal: ≤ 1 % for species above 10⁻⁶ solar mass
- metric: Processing time for one run with 10⁴ output snapshots, one 64-core CPU node
  goal: ≤ 10 min
- metric: Licence of the code
  goal: OSI-approved licence, builds from source
compute: Extraction runs on a laptop or a single CPU node. The main cost is writing and testing the readers for each code's output format.
starting_points:
- name: XNet
  url: https://github.com/starkiller-astro/XNet
  note: A public network code whose output format is a useful example for the reader design.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations of explosions and mergers produce isotope abundances in many different formats. Each research group has its own scripts to add up the ejected mass of each species, to handle tracer particles, and to convert units. These scripts are rarely shared, and small differences in how they treat the output can change the published yields.

The result is that yield tables from different groups are hard to compare, and it is hard to tell whether a difference comes from physics or from analysis choices. Reproducing a published table often means emailing the authors.

The problem asks for a shared, tested pipeline that reads the output of several public and private nucleosynthesis codes, applies the same accounting rules, and writes yields in one documented format. It should reproduce published tables when the raw output is available.

## Why it matters

Astrophysicists who compare explosion and merger models need consistent yield tables. Galactic chemical evolution modellers use these tables as inputs. A shared pipeline saves each group from writing its own accounting code.

## The benchmark

Status: **needed**.

Reference yields are the tables published by the original authors for runs whose raw output is openly available. The benchmark keepers keep a held-out set of runs and output formats, which the pipeline was not built around, and check the extracted yields on those. The harness reports the relative difference in ejected mass and the processing time on the stated CPU node.

## What exists today

Most groups use private scripts for yield extraction. Some public analysis tools handle a few specific output formats, but there is no common, tested pipeline across codes. Small differences in tracer handling, time integration and unit conversion are common, and they are rarely documented.

## Where to start

Collect the output formats of a few public codes and write a reader for each one. Define the accounting rules once, including how mass is integrated over time and how tracer particles are weighted, and write them in a single place. Test the pipeline on published runs and document every case where it does not match the published table. Publish the format specification with the code.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a pipeline that reproduces published yields for one code, and to a written list of the accounting choices that change the answer.
