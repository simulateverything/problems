---
id: cryoem-local-resolution-and-map-uncertainty
title: Honest local resolution and error maps for cryo-EM reconstructions
short: A tool that marks, for every part of a cryo-EM map, how well it is resolved and how far it can be trusted.
field: biology
tags:
- cryo-em
- local resolution
- map quality
- uncertainty
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Model builders would know which parts of a map to trust before they fit atoms, which cuts errors in deposited models.
target:
- metric: Agreement of local resolution with the resolution at which known atoms are recovered, on held-out maps with known models
  goal: within 0.5 Å for at least 80% of residues
- metric: Fraction of residues flagged as poorly resolved that are in fact wrongly modelled in deposited models, held-out maps
  goal: ≥ 70%
- metric: Time per map of 400 cubic voxels, one 8-core CPU node
  goal: ≤ 2 min
compute: Calibrating against deposited maps takes a few CPU-days. Each map then takes minutes.
starting_points:
- name: EMDB
  url: https://www.ebi.ac.uk/emdb
  note: Public archive of cryo-EM maps, paired with deposited models for checks.
- name: wwPDB
  url: https://www.wwpdb.org
  note: Source of the deposited atomic models used as reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A cryo-EM map is not equally sharp everywhere. The centre of a rigid protein can be resolved to near atomic detail, while a flexible loop at the edge may be a smear. Each part needs its own resolution estimate, and modellers rely on that estimate to decide where to trust the atoms they place.

Local resolution is usually reported as a single colour-coded map. It depends on the method used to measure it, and different methods disagree, especially in flexible and low-signal regions. Maps can also be over-sharpened, which makes weak regions look better than they are. Few tools link the resolution estimate to how often the atoms placed there are wrong.

The problem asks for a tool that takes a cryo-EM map and returns a per-region resolution and an error estimate, with each region flagged when the estimate is unreliable. The estimates should match the accuracy of models built from the map.

## Why it matters

Structural biology labs use these maps to decide which parts of a model to refine and which to leave out of a paper. On day one, a lab would run the tool on a new map and see which loops need more data or a different class.

## The benchmark

Status: **needed**.

Reference resolutions come from known atomic models in deposited maps, where the atoms can be matched back to the density, held in the EMDB and wwPDB archives. Maps are held out by protein family, and a blind set of recent deposited maps, kept back by the benchmark keepers, gives the final score. The harness reports resolution agreement, the rate of flagged residues that are wrong, and runtime on one 8-core CPU node.

## What exists today

Several local resolution tools are open and in common use, and they give reasonable colour maps. Their values depend on the method, and they can be inflated in weak regions. Tools that link resolution to atom accuracy are fewer, and few have been checked on many recent maps. Sharpening and masking choices change the output, which makes comparisons hard.

## Where to start

Compute local resolution with two independent methods and combine them with a per-residue error model trained on deposited models. Use masks that avoid over-sharpening. Validate on held-out families, and report the flagged regions with their confidence. Keep the method independent of any one sharpening choice.

## What counts

Full credit needs the resolution, flagged-residue and runtime targets on the blind set. Partial credit goes to a tool that meets the resolution target on well-resolved regions and reports the weak regions honestly.
