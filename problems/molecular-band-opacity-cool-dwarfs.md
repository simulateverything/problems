---
id: molecular-band-opacity-cool-dwarfs
title: Molecular band opacity for cool dwarf atmospheres
short: A library of how molecules like water and titanium oxide absorb light in the atmospheres of the coolest stars.
field: astrophysics
tags:
- molecular-opacity
- cool-dwarfs
- line-lists
- spectroscopy
- atmospheres
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Models of the coolest stars and brown dwarfs could predict their colours and spectra from first principles, where molecular bands dominate the light.
target:
- metric: Band-averaged opacity vs laboratory absorption spectra, H2O and TiO bands, 0.6–2.5 µm
  goal: ≤ 10% error
- metric: Synthetic colours of M dwarfs vs measured colours, held-out stars
  goal: ≤ 0.05 mag
- metric: Time to build the opacity table for one composition, one 64-core CPU node
  goal: ≤ 1 day
compute: Building a line list for one molecule takes a few CPU-weeks on a cluster. A full table for several molecules takes a few months of cluster time.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The coolest stars and brown dwarfs have atmospheres where molecules, such as water and titanium oxide, absorb most of the light in large bands. A molecule has millions of lines, and each one is very narrow, so a calculation that resolves them all is far too slow for a model atmosphere. Averaging over bands loses the detail that sets the colours. The task is to build a molecular opacity library that combines line lists for several molecules, averages them in a way that keeps the colours, and checks the result against laboratory absorption and measured stellar colours. Where the line lists are incomplete, the library should say so, because the missing lines change the predicted spectra.

## Why it matters

Surveys of the faintest stars need models that predict their colours to find them and measure their masses. A molecular opacity library with checked bands gives survey teams models they can trust for the coolest objects.

## The benchmark

Status: **needed**.

Reference data are published laboratory absorption spectra of water and titanium oxide at known temperatures, and measured photometric colours of nearby M dwarfs with known distances. The colour test uses stars not used to set the opacity, chosen after the library is frozen. The harness reports band-averaged opacity error against the laboratory data, the colour offsets, and the time to build the table on one CPU node.

## What exists today

Large molecular line lists for water and titanium oxide have been published and are used in cool-star models. Their band-averaged opacities reproduce laboratory spectra roughly, and colour predictions for M dwarfs still show offsets in parts of the spectrum. Completeness is known to be a problem for some molecules, and few libraries report it clearly.

## Where to start

Begin with titanium oxide in one band near 0.7 µm. Compare the band-averaged opacity with a laboratory spectrum at a single temperature, and find which lines or band strengths cause the largest error. Add the next band and then a second molecule. Build the colour test only after the opacity bands agree with the laboratory data.

## What counts

Meeting the target means matching laboratory band opacities to within 10%, with M dwarf colours within 0.05 magnitudes on held-out stars. Partial credit goes to a library that meets the band target for one molecule, or one that matches laboratory data but not colours.
