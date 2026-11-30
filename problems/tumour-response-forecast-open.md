---
id: tumour-response-forecast-open
title: Open model that forecasts tumour response to treatment
short: A model that predicts how a tumour will shrink or grow under treatment, checked on patients it has never seen.
field: medicine
tags:
- tumour
- oncology
- forecast
- therapy response
- imaging
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Oncology teams could compare treatment schedules for a patient using early scans, instead of waiting weeks to see whether a treatment works.
target:
- metric: Tumour size at follow-up scan, error vs measured size on blind patients, median absolute relative error
  goal: ≤ 15%
- metric: Classification of response (tumour shrinks vs does not), area under the ROC curve on blind patients
  goal: ≥ 0.80
- metric: Calibration of predicted response probability vs observed response on blind patients, expected calibration error
  goal: ≤ 0.05
- metric: Wall time for one patient forecast, one H100 GPU
  goal: ≤ 60 s
compute: Fitting needs large sets of serial scans and treatment records, plus one GPU for model fitting. The work is open-ended, and data access takes the most time.
starting_points:
- name: PhysiCell
  url: https://physicell.org
  note: Open agent-based framework for tumour growth and treatment models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tumour changes over time as cells divide, die and respond to treatment. Radiotherapy and drugs can shrink a tumour, but response differs widely between patients. Doctors usually wait several weeks, and often several scans, to see whether a treatment is working.

Mechanistic models describe growth, cell death and drug action with equations. Data-driven models learn patterns from scans and records. Each approach has limits, and a combination of the two may be needed.

The problem is to forecast a tumour's size at a later scan from early scans and treatment records, for patients the model has not seen, with calibrated probabilities of response. The forecast must run in about a minute on one GPU. This is a tool for judging likely response. It is not a route to a cure.

## Why it matters

Oncology researchers running trial simulations, and clinical teams comparing treatment schedules, would use the forecast to check which option is likely to work. It supports decisions and does not replace clinical judgement.

## The benchmark

Status: **needed**.

Reference data are serial imaging and treatment records from public cancer imaging collections, such as The Cancer Imaging Archive, using tumour measurements from expert contours. Only collections whose terms allow this use are included. Benchmark keepers hold out a set of patients from a separate collection, unseen during training, and score the forecast once. The harness reports size error, response classification and calibration, and times one forecast on the stated GPU.

## What exists today

Mechanistic models of tumour growth and drug action are well studied, and open frameworks such as PhysiCell support them. Data-driven forecasts from imaging are an active research area. Published accuracy varies widely between studies, and is often shown only on the patients used to build the model rather than on fully blind patients.

## Where to start

Choose one cancer type with a public collection and a clear measure of response. Build a simple growth model, such as logistic growth with a drug-kill term, and fit it to the early scans of training patients. Add a learned correction for patient-specific effects, and check whether it beats the pure growth model on held-out patients. Calibrate the probabilities before reporting response classes. Use a framework such as PhysiCell only if spatial detail is needed.

## What counts

Meeting all three accuracy lines on blind patients within the time limit is a full win. Partial credit for a model that beats a no-treatment growth baseline on blind patients, or one with calibrated probabilities even if the size error is above target.
