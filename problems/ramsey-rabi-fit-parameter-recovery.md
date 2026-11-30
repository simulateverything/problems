---
id: ramsey-rabi-fit-parameter-recovery
title: Fitting Ramsey and Rabi data to recover device parameters
short: A fast, reliable fitter that pulls qubit frequency and drive strength out of noisy calibration scans.
field: quantum-tech
tags:
- calibration
- parameter-estimation
- qubits
- curve-fitting
- spectroscopy
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Labs could turn a full night of calibration scans into accurate device settings without a person checking each fit by hand.
target:
- metric: Relative error in recovered qubit detuning vs known value, simulated Ramsey scans with shot noise (1000 shots per point, signal-to-noise ratio 10)
  goal: ≤ 1 %
- metric: Fraction of 5000 hidden simulated scans where the fit converges to the true parameters, vs a grid-search baseline
  goal: ≥ 99 %
- metric: Wall time per fit, one 64-core CPU node, batch of 5000 scans
  goal: ≤ 50 ms per fit
compute: A laptop CPU can run the test set. Generating the simulated scans needs a few CPU hours with an open two-level-system simulator.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Open Python library for simulating driven quantum systems, useful for generating test scans.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most quantum experiments start with simple scans. A Ramsey scan waits for a set time and reads out a phase. A Rabi scan drives the qubit for different lengths of time. From the shape of each curve, a scientist reads off the qubit frequency, the drive strength and how fast the signal decays. Doing this by hand works for one qubit but not for a chip with dozens.

The difficulty is that real data is noisy and counts are finite. When the setting is far from the right value, a curve can look nearly flat. Simple fitters can then land on a wrong peak or stop at a local minimum that looks plausible.

The task is to build a fitting tool that takes raw scan data and returns the parameters with honest error bars. It should handle damped oscillations, frequency drift during a scan and missing points. It must also say clearly when a fit is not trustworthy.

## Why it matters

Teams that run superconducting, ion or spin qubits repeat these scans every few hours to keep a device tuned. A group running a chip overnight uses the fitted frequencies to set the next day's pulses. Faster, more reliable fits mean less idle machine time and fewer failed runs.

## The benchmark

Status: **needed**.

Reference data comes from an open simulator of a driven two-level system, run with known parameters and realistic shot noise. The hidden test set of 5000 scans is generated from a random seed that the benchmark keepers hold back until the code is frozen. Each fitted value is scored against the true value used to make the scan. The harness also checks whether the fitter's failure flags match the fits that are actually wrong. Timing is measured on one 64-core CPU node.

## What exists today

Standard open quantum software fits damped sinusoids with nonlinear least squares. These fits work well when the starting guess is close to the answer. In practice, a person often picks that guess and rejects bad fits by eye. Some lab control packages include automated pipelines, but few have been tested against a shared set of hidden scans. Accuracy tends to fall off for strongly decaying signals and for scans that stop before the oscillation is visible.

## Where to start

Begin with a damped cosine model and a robust optimizer. Add a coarse global search over frequency to find the starting guess. Use a profile-likelihood or Bayesian step to attach error bars. Test on simulated scans before touching real data. Add a simple check that flags curves with too few oscillations to fit. Keep the core in a compiled or vectorized language so a full batch runs in seconds.

## What counts

A fitter meets the target if it recovers detuning within 1 % at signal-to-noise ratio 10 and converges on at least 99 % of hidden scans in under 50 ms each. Partial credit goes to fitters that meet the accuracy line but miss the speed line, or that handle drift during a scan.
