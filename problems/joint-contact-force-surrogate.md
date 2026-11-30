---
id: joint-contact-force-surrogate
title: Fast surrogate for hip and knee force from gait
short: A quick model that predicts the force inside a hip or knee from how a person walks, checked against measured forces.
field: medicine
tags:
- biomechanics
- joints
- gait
- musculoskeletal
- implants
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Implant designers and rehabilitation clinicians could screen device designs and walking plans for many people, in a single visit.
target:
- metric: Peak hip joint contact force vs instrumented-implant measurements on held-out subjects, mean absolute error
  goal: ≤ 0.3 body weight
- metric: Knee joint contact force over the gait cycle vs instrumented-implant measurements on held-out subjects, RMS error
  goal: ≤ 0.25 body weight
- metric: Wall time for one gait cycle, one 8-core laptop CPU
  goal: ≤ 1 s
compute: Training targets come from OpenSim solves that take a workstation some minutes to hours per trial. Training the surrogate needs one GPU for several days.
starting_points:
- name: OpenSim
  url: https://opensim.stanford.edu
  note: Open musculoskeletal modelling software, used to generate the reference solves.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Muscles pull on bones and load the joints. The force inside a hip or knee matters for designing implants, judging recovery after surgery and planning rehabilitation. This force cannot be measured in most people without surgery, so it is estimated instead, from motion capture and from the forces the floor pushes back with.

Musculoskeletal models estimate joint forces by solving for how dozens of muscles share the load in each movement. This is accurate in many studies, but each trial can take a workstation minutes to hours. Force is often reported as a multiple of body weight, which allows people of different sizes to be compared.

The problem is to build a surrogate that predicts hip and knee forces across a gait cycle for held-out people, within stated limits of measured forces, and that runs in about a second on a laptop.

## Why it matters

Orthopaedic device engineers would use the surrogate to screen implant designs against many walking patterns. Rehabilitation clinicians could use it during a single clinic visit to compare walking plans for a patient.

## The benchmark

Status: **needed**.

Reference data are joint forces measured by instrumented implants in published studies, paired with motion capture and ground reaction forces from the same walking trials. Training uses whole subjects, and benchmark keepers hold out a separate set of subjects, unseen during training, and score them once. The harness predicts peak forces and full cycle curves for each held-out trial, compares them with the measured forces, and times one gait cycle on the stated CPU.

## What exists today

Musculoskeletal modelling in OpenSim is open and widely used, and it estimates joint forces with reasonable agreement in many studies. Its solves are slow for large sets of trials, and accuracy varies between joints and movements. Fast surrogates trained on this kind of data, and checked on held-out subjects, are at an early stage.

## Where to start

Run OpenSim on a set of published gait trials to create training targets. Start with a regression from simple motion features to peak hip and knee forces, and measure errors against held-out subjects. Then try a sequence model over the full gait cycle. Use simple physics checks, such as sign and magnitude limits, to rule out forces that cannot occur in a joint.

## What counts

Meeting the hip and knee lines on held-out subjects within the time limit is a full win. Partial credit for accurate hip forces alone, or for a surrogate that matches OpenSim on the training gait type but not on held-out subjects.
