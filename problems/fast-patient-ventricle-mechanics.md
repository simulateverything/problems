---
id: fast-patient-ventricle-mechanics
title: Fast heart-pump model calibrated to one patient's scans
short: A quick, open model of how a heart chamber squeezes, tuned to one patient's scans in under an hour.
field: medicine
tags:
- cardiac
- mechanics
- ventricle
- calibration
- imaging
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Cardiologists could see how a patient's heart pump will respond to a valve repair or a device setting before the procedure.
target:
- metric: Ejection fraction error vs clinical MRI measurement on held-out patients, mean absolute error
  goal: ≤ 3 percentage points
- metric: End-diastolic volume error vs clinical MRI measurement on held-out patients, mean relative error
  goal: ≤ 8%
- metric: Wall time to calibrate one patient from images, one H100 GPU
  goal: ≤ 60 min
- metric: 'Licence and build: OSI-approved licence, builds from source'
  goal: Pass/fail
compute: Development needs a GPU workstation and several months of engineering. Each patient calibration uses one GPU for under an hour.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: Open finite-element library that can serve as the base for the wall mechanics.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

With each beat, the main chamber of the heart squeezes blood out. Engineers model this as a solid wall that contracts and relaxes, driven by electrical activation and by fibres that run through the muscle. Detailed models of this kind exist, but fitting one to a single patient is still slow and expert-heavy.

Calibration means tuning a small number of stiffness and contraction settings so that the model's volumes match the patient's scan. Once tuned, the model can be asked what happens if the valve is repaired, or if a device changes the timing of contraction.

The problem is to build a model that is fast enough to calibrate from images in under an hour on one GPU, and accurate on patients it was not tuned on.

## Why it matters

Cardiologists choosing between valve repair and replacement, and teams setting heart-failure device timing, would use the model to predict how a patient's pump will respond. They need the answer before the procedure, not after days of computing.

## The benchmark

Status: **needed**.

Reference data are left-ventricular volumes and ejection fractions measured on clinical cardiac MRI, taken from public research datasets whose terms allow this use. Benchmark keepers hold back a set of patients that the calibration code never sees during development. The harness calibrates each held-out patient from images alone, then compares predicted ejection fraction and end-diastolic volume with the scan measurements, and times each calibration on the stated GPU.

## What exists today

Several research groups run detailed heart mechanics models built on finite-element solvers, and open codes exist for this. They are accurate for the patients they are built on, but a single patient can take hours to days to set up and run. Calibration is usually a manual step that needs an expert, and automated calibration with accuracy shown on held-out patients is not yet common.

## Where to start

Start with a simple lumped model of the ventricle and fit the volume curve of one patient. Then move to a finite-element wall with a fibre layout taken from a published template. Build the calibration as an optimiser that uses gradients or a cheap surrogate, so that each fit takes minutes. Test on a few patients before scaling up, and report the held-out errors at each stage.

## What counts

Meeting the volume and ejection fraction lines on held-out patients within the time limit is a full win. Partial credit for an accurate forward model at fixed settings, or for calibration that matches volumes on the training patients only.
