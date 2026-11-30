---
id: learned-autoconversion-closure
title: A learned rule for when cloud droplets start to rain
short: A small trained model that says how fast small cloud droplets join into raindrops, fitted to detailed simulations and checked on cases it never saw.
field: climate
tags:
- autoconversion
- rain formation
- machine learning
- two-moment
- cloud microphysics
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Bulk cloud schemes could start rain as accurately as bin schemes do, at the cost of a bulk scheme.
target:
- metric: Rain formation rate against a bin-resolved reference, on held-out cases (relative error)
  goal: ≤ 15 %
- metric: Accumulated rain after 6 simulated hours in a two-moment bulk model, against the reference (relative error)
  goal: ≤ 10 %
- metric: Cost per call compared with the standard autoconversion formula, one 64-core CPU node
  goal: ≤ 2 times the standard cost
- metric: Response of rain to higher aerosol loading, across the test cases (pass or fail)
  goal: Correct sign for all test cases
compute: A few GPU-days to train on bin simulations. Testing in a bulk model needs a few CPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A cloud droplet is far too small to fall. For rain to form, droplets must grow by collision until a few collide and grow fast. The step where the first raindrops form is called autoconversion, and it is the hardest part of warm rain to pin down.

Climate models use a formula for autoconversion. The formulas were fitted to a few simulations, and they change a lot with aerosol loading. Bin simulations contain the detail needed to learn a better rule, but they are too slow to run inside the model.

This problem asks for a learned autoconversion rule, trained on bin-resolved simulations and used in a bulk scheme. It should match the reference on cases it has not seen, respond to aerosol the right way and cost little more than the standard formula.

## Why it matters

Cloud modellers and climate teams would use it on day one to test how aerosol changes rain in their models. A better rule would make the rain and cloud response to pollution more reliable.

## The benchmark

Status: **needed**.

The reference is bin-resolved simulations of warm rain under a range of aerosol loads, droplet numbers and turbulence levels. The team splits these runs into training cases and held-out cases, and the held-out cases are generated after the rule is frozen. The harness checks the rain rate error on held-out cases, the bulk model rain total, the cost per call and the aerosol response on one 64-core CPU node.

## What exists today

Standard autoconversion formulas are simple and fast. Several are used in widely used climate models. They were fitted to a small set of simulations, and they disagree strongly about how rain responds to aerosols. Machine-learned closures have been tested offline, but few have been run inside a full bulk scheme for long simulations.

## Where to start

Generate bin reference runs over a range of aerosol and turbulence conditions and compute the rain formation rate for each. Start with a small network or a lookup table over the main inputs, such as droplet number and liquid water. Enforce that rain rises with liquid water and falls with droplet number. Test the rule inside a bulk model early, since offline skill does not guarantee online skill.

## What counts

Meets the target if all four lines pass on held-out cases. Partial credit for a rule that passes the offline error line, or one that runs stably inside the bulk model but misses the accuracy line.
