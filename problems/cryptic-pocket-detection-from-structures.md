---
id: cryptic-pocket-detection-from-structures
title: Finding hidden pockets that open only in some protein shapes
short: A method that finds pockets on a protein that are closed in one structure and open in another, so that a drug could bind to them.
field: biology
tags:
- cryptic pockets
- pocket detection
- protein flexibility
- drug binding
- structure
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Drug targets that look undruggable from one structure could be checked for hidden pockets that open when the protein moves.
target:
- metric: Fraction of experimentally observed cryptic pockets detected, 80 held-out apo-holo pairs, pocket centre within 4 Å
  goal: ≥ 0.6
- metric: Fraction of predicted pockets that are real in the held-out set, same pairs
  goal: ≥ 0.5
- metric: Wall time per protein, one H100 GPU, excluding any sampling time
  goal: ≤ 1 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Development needs thousands of GPU-hours for sampling. Scoring a protein after development needs a few GPU-hours.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics that can explore the shapes of a protein.
- name: MDAnalysis
  url: https://github.com/MDAnalysis/mdanalysis
  note: Tools for reading and analysing trajectories and pocket geometry.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some protein pockets are closed in the structures we have, and open only when the protein moves. Such cryptic pockets can be the best target for a drug, but they are missed by tools that look only at a single structure. They can be found by simulation, but simulation is slow and the openings are rare.

The difficulty is finding a pocket that has not yet been seen open, with few clues in the closed shape. Detection must also avoid many false pockets, since most surface dips are not binding sites.

The task is to build an open method that predicts cryptic pockets from a single structure or a small ensemble, and that finds most of the pockets seen in held-out apo and holo pairs without adding many false ones.

## Why it matters

Structure-based drug teams looking for new binding sites on difficult targets. They use it on day one to decide which proteins merit a screen for a hidden pocket, and where the screen should look.

## The benchmark

Status: **needed**.

Use apo and holo structure pairs in which a pocket opens on ligand binding, and hold out pairs that were not used to tune the method. A pocket counts as found when its centre is within 4 Å of the experimentally opened pocket. Report detection rate and precision on the held-out pairs, and time one protein on one H100 without the sampling time.

## What exists today

Pocket detection tools that work on single structures are common, and they find open pockets well. Cryptic pockets are harder, and the methods that find them usually run long simulations or use ensembles. Published detection rates vary by target family, and open tools that report precision on held-out pairs are fewer.

## Where to start

Begin with an open pocket detector on the apo structures and measure what it misses. Add a feature that captures flexibility, such as local fluctuation or a small set of conformers from a short simulation. Tune the threshold on a calibration set only, and report precision alongside recall. Check the output on several protein families, since the patterns differ.

## What counts

Meeting all targets earns full credit. Partial credit goes to a method that meets the detection target on held-out pairs, even if the precision target is missed.
