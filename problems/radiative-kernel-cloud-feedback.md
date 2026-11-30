---
id: radiative-kernel-cloud-feedback
title: Splitting cloud feedback into its causes
short: A tool that breaks the change in a model's energy balance into parts from clouds, temperature and humidity, so that cloud feedback can be traced to its source.
field: climate
tags:
- radiative kernels
- cloud feedback
- climate sensitivity
- energy budget
- diagnostics
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Modellers could see which cloud changes drive warming in each model, and compare models on the same terms.
target:
- metric: Sum of the kernel terms against the full radiative change from a double-run experiment, on hidden models (absolute error)
  goal: ≤ 0.2 W/m²
- metric: Cloud feedback from the decomposition, against the full model value across a set of models (RMS error)
  goal: ≤ 0.1 W/m² per K
- metric: Wall time for one model's diagnostics over 100 years of output, one 64-core CPU node
  goal: ≤ 30 min
compute: A few CPU-weeks for the kernel computations and the double-run experiments. The diagnostic tool runs on a laptop for single models.
starting_points:
- name: ecRad
  url: https://github.com/ecmwf-ifs/ecrad
  note: A radiation code that can compute the kernel terms, with the same physics as the models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When the planet warms, clouds change. The change in clouds alters how much sunlight is reflected and how much heat escapes. This cloud feedback is one of the largest and most uncertain parts of climate sensitivity, and the models disagree about its sign and size.

To see where the spread comes from, a model's change in energy balance must be split into parts. Radiative kernels do this by estimating how much the energy changes for a given change in temperature, humidity or cloud amount. The method works only if the kernels match the model's own radiation and the split adds up.

This problem asks for a tool that computes cloud feedback in parts, adds up to the full change within a small error, and can be applied to a range of models on the same terms.

## Why it matters

Climate scientists and model developers would use it on day one to find which cloud changes drive each model's warming. It would show what to fix to reduce the spread in climate sensitivity.

## The benchmark

Status: **needed**.

The reference is the full change in radiative balance from a set of double-run experiments with several climate models, and the full cloud feedback in each. The benchmark keepers hold back a hidden set of models, whose experiments are run after the tool is frozen. The harness reports the closure error of the kernel sum, the cloud feedback error across models and the diagnostic run time on one 64-core CPU node.

## What exists today

Radiative kernels are standard tools in climate feedback research. They can be applied to many models, but they rely on assumptions about the base state and can leave a residual. Their accuracy varies between models. Cloud feedback is still the largest contributor to the spread in climate sensitivity.

## Where to start

Compute the kernels for one model using its own radiation code, and check that the sum of the terms matches the full change in one double-run experiment. Measure the residual and find which term it comes from. Then apply the same method to a second model and compare the cloud feedback across both. Keep the workflow scriptable, so that it can run on any model's output.

## What counts

Meets the target if all three lines pass on hidden models. Partial credit for a tool that closes the energy budget within the tolerance for one model, or one that gives consistent cloud feedback across models but misses the closure line.
