---
id: reporting-delay-nowcasting-tool
title: Real-time nowcast of case counts with reporting delays
short: A tool that estimates today's true number of new cases from counts that are still being filled in as late reports arrive.
field: populations
tags:
- nowcasting
- surveillance
- reporting-delay
- forecasting
- epidemiology
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Officials could see the most recent days of case data with honest error bars, instead of waiting a week for reports to settle.
target:
- metric: Error on the fully reported counts for the last 14 reported days, against the counts published after a 60-day reporting window, measured as median absolute percentage error across 50 past cut-offs in public surveillance datasets, one 4-core laptop CPU
  goal: ≤ 15%
- metric: Coverage of 95% intervals for those same 14-day values
  goal: between 90% and 98%
- metric: Wall time to update a national series of 365 days across 400 regions, one 4-core laptop CPU
  goal: ≤ 5 s
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: A laptop is enough for the method and the benchmark. Downloading the public datasets needs some disk space and a network connection.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Case counts reported by public health agencies are always incomplete for the most recent days. A positive test may take several days to reach the official total, and some reports arrive weeks later. The last week of data therefore looks like a dip, even when cases are rising. This is called a reporting delay, and it makes the newest numbers the least reliable.

Nowcasting means estimating what the final counts will be, with a range of uncertainty. It matters because decisions about hospital capacity or school closures are made on the latest data. Current approaches often use simple adjustment rules that are fast but ignore how delays change over time, or statistical models that are accurate but slow to refit across many regions.

The problem asks for a tool that gives calibrated nowcasts for many regions at once, updates in seconds on a laptop, and keeps its intervals honest when reporting patterns shift.

## Why it matters

Health departments and hospital planners read the latest counts every morning. On day one, an analyst would run the tool on the previous day's feed, see which regions show real rises once delays are corrected, and flag them for the daily briefing.

## The benchmark

Status: **needed**.

The benchmark uses public surveillance datasets that record both the date of each case and the date it was reported, from several countries. For each dataset, the tool sees only the data available at a cut-off date and must predict the counts published by the agency later. These published counts are the reference. The 50 test cut-offs are chosen by the benchmark keepers and kept hidden until the code is frozen. The harness scores median absolute percentage error, interval coverage and wall time on a 4-core laptop CPU.

## What exists today

Several open nowcasting methods exist, including simple reporting-triangle adjustments and Bayesian hierarchical models. The simple rules run quickly but can be biased when delays change, such as during a holiday or an IT outage. Bayesian models handle this better, but fitting them across hundreds of regions can take minutes to hours, which is too slow for a daily feed.

## Where to start

Begin with a reporting triangle, a table of counts by event date and report date, and a simple delay-correction rule as a baseline. Score it on the benchmark cut-offs. Then try a model that shares delay patterns across regions, which gives more stable estimates for small areas. Tune the interval method on past cut-offs only, never on the hidden set. Profile the update step, since most of the wall time is usually spent refitting rather than reading data.

## What counts

Meeting the error, coverage and speed lines earns full credit. Partial credit goes to a tool that meets the error line but misses the coverage line, or that meets the speed line on a smaller set of regions.
