# Later stages: design notes from protocol draft 0.6

These checks are not part of the registered first stage. The text below is draft 0.6, kept as the starting point. It is unchanged except in section A4, where a first line was added and two sentences were edited for this public copy. Each check becomes its own stage: written afresh, reviewed at three levels and registered before its data is touched, with a statement of what data had been seen by then.

## Faults already known in these designs

From the first three review rounds of 2026-12-30 (summarised in `docs/reviews/`). Each must be answered in the stage that takes the check up.

- B2, B7 and B4: a test that fails to reject is counted as evidence. Each needs a registered minimum power, below which the result is "undetermined".
- B4: the outcome depends on the confidence level and on which record must differ from zero; both must be fixed before the data is opened. The published figure, 0.50 +/- 0.47 W/m2 per decade at 5% to 95%, excludes zero at that level and includes it at 95%.
- B5: "evidence for the view" cannot occur as written, because the report's weight for a process comes from the same source as the range it is compared with. One contrary paper can make any process "undetermined". The outcomes for oceans map to none of the three results. Periods and comparison figures need fixing per process.
- B2: the projections come from the report's own selection of past projections, which may favour skilful ones; assessment reports are not eligible under the paper rule although the best-known early projections are in them; no rule combines several projections into one result.
- B7: most large reconstructions share proxies, so "not independent" will be the usual outcome; published withheld values test instrumental years only.
- B1: matched random leave-outs do not exist when a unit is all the data in its region and decade.
- A3 and A5: thresholds are calibrated at one dataset size and applied at another; with per-series thresholds the chance of a flag grows with the number of series. Thresholds must be registered as a function of size. Round 1 needs clean public data of the same kind that no listed paper uses, which may not exist for station temperatures. Random subsets thin out neighbours, so the neighbour catch rate does not carry over.
- A3: no outcome for a flag explained by an author's answer without a document. Totals published as papers close can reveal a paper's flags by subtraction.
- A4: the study-wide limit needs the number of series searched, unknown in advance; no outcome when the operator gives no go; "match, legitimate use" can hardly occur on values presented as measurements.
- B3: scope for multi-model papers needs a firmer rule.
- No rule yet combines per-number, per-process or per-projection results into one result per view.

## The designs as they stood

### A3. Data consistency checks

Applied to values presented as measurements. The table at stage 2 says, test by test, which files each applies to. It is expected to apply narrowly: monthly means and gridded products are averages, and several tests below have nothing to say about averages.

- Copied blocks: identical runs of values in series that should be independent.
- Impossible values: outside the physical limits in the provider's own quality-control documentation.
- Final digits: only on values stored as originally read. Converted, averaged or rounded values are excluded.
- Too smooth: variation below the instrument's stated noise.
- Neighbours: only on unadjusted series, since adjusted stations are brought into line with their neighbours by design.

Each threshold is a number registered at stage 2 so that a clean dataset has at most a 5% chance of any flag across the tests that apply. A flag is then compared with a written list of ordinary causes: documented infilling, merged duplicate records, unit conversion, observers' preference for round digits, quality-control replacement, interpolation, homogenisation, and values supplied by a third party. Outcomes per test: "no flag", "flag explained by documentation" (with the document), "flag not explained".

### A4. Generator match check

Nothing seen so far suggests that this check is needed for any paper. No paper has been checked. The design is kept here because the review rounds discussed it.

- Run only on series where A3 left a flag not explained, on the operator's go (section 8), and only on values presented as measurements.
- The generators and seed ranges are the tool's index, registered at stage 2. The approved plan names the small older generators that suit papers of that age, the common modern ones over all 32-bit seeds, and series built as trend, season or spatial pattern plus generated noise.
- Bootstrap samples, Monte Carlo draws, plot jitter, synthetic test data and ensemble perturbations are legitimate generated numbers and are classified as such first.
- The match threshold is calculated: the chance of a match at a given strength, times the number of series and index entries searched, must be below 0.01 for the whole study. The tool's earlier run on a sample of public datasets found by the search word "climate" (0 matches in 188,330 sequences screened in full, and one chance match in an earlier pilot; totals in `results/earlier-screening-run/totals.md`; one sequence is a run of numbers the tool extracts from a file) serves as a check that the calculation is not badly off. That run is paused, used an index of random seeds, and left five files partly checked. Whether its sample overlaps the data of any listed paper is not recorded. It cannot by itself show a rate as low as 0.01.
- A result states what was searched: files, readable values, generators, seed ranges, and what was not searched.
- Outcomes: "not run, no unexplained flag", "no match in what was searched", "match, legitimate use", "match, not explained".
- Stated in every report: generated noise from a generator or seed outside the search looks the same as real noise, and values computed from random draws, such as averages, cannot match at all. No match is no evidence about where numbers came from.

### A5. Proving the checks on planted faults

Round 1 sets thresholds without the listed papers' data. Round 2 measures what the checks miss in the real formats. Thresholds do not move in round 2.

Round 1, before stage 2:

1. Thresholds are set on at least 1,000 clean test datasets per check: simulated series built from the provider's format and documentation, and public data of the same kind that no listed paper uses. With 1,000, a 5% false-alarm rate is measured to about plus or minus 1.4 points.
2. The planter plants faults in further copies: a shifted subset of inputs (A1), an undocumented adjustment (A2), copied blocks, impossible values, biased final digits, smoothed stretches, over-agreeing neighbours (A3), and synthetic stretches made of trend plus noise from a searched generator, from a searched generator at an unusual seed, and from a generator outside the search (A4). Each at three sizes, the smallest near the expected limit of detection. The last kind is expected to be missed and is planted to show the limit.
3. Thresholds, the false-alarm rates and the catch rates are registered at stage 2.

Round 2, per paper, after stage 2:

4. The planter makes at least 50 pairs of copies per fault and size from the paper's real input files. Each pair is a different random subset of the series, once with a planted fault and once without. No copy is the whole file. The key is sealed. Fifty pairs measure a catch rate to about plus or minus 14 points.
5. The analyst runs the frozen checks on every copy without the key. A catch counts only when the flag lands on the planted series and the clean twin shows no flag there. Catch rates per fault and size are published with 95% intervals, whatever they are.
6. Synthetic stretches are scored twice: through the whole pipeline, where A4 runs only after an A3 flag, and with A4 run directly. A well-made synthetic stretch is expected to pass A3 and so never reach A4; the report shows how often.
7. Where the interval of a catch rate for the largest planted faults of a kind lies below one half, the report says the study cannot see that kind of fault in that paper.
8. Flags on clean twins are not false alarms, because the real file may hold a real oddity. They are listed and compared with the result of step 9.
9. The frozen checks are then run once on the whole real file. That result is the paper's result. This last run is not blind, since the whole file is recognisable; frozen code and registered thresholds are the protection.
10. If a fault in the code forces a change at any point after round 2 has begun, round 2 is repeated with a new key, and results from before and after are both published with the reason.

### B1. Leaving data out

- Units are registered per link at stage 2: source networks, instrument types, proxy types, regions, decades.
- For units that do not change what is being estimated (a network, an instrument type, a proxy type), the shift from leaving the unit out is compared with the shifts from 200 random leave-outs matched to it: the same number of series, drawn from the same regions and decades. A national network sits in one place, and unmatched random draws would make every network look special.
- Outcomes: "depends on X" when the shift lies outside the central 95% of the matched draws and is larger than the paper's stated uncertainty; otherwise "does not depend on X".
- Leaving out a region or a period changes the quantity itself: a global mean without the Arctic is a different number. Those shifts are reported as sizes, with no outcome label.
- "Depends on X" means the result leans on that unit. It does not mean the result is wrong.

### B2. Predicting data it was not fitted to

- Applies to the projections of rule 9 and to any listed paper that itself states a forecast. It does not apply to dataset papers or to fitted trends, where it would only test a straight line against itself.
- Registered at stage 2, before any scoring: the observational record used (the first pilot's record and one other), the reference period that aligns projection and observation, what counts as the paper's "stated range" (a model spread is recorded as a spread and does not count as a stated range), and the scenario, chosen as the one closest to what occurred in total forcing where the paper gives it and in cumulative CO2 emissions otherwise.
- Baselines, fixed: "no change" is the mean of the 10 years before publication; "straight line" is the least-squares line through the 30 years before publication.
- Skill: root mean square error on yearly values from the publication year to the stage 2 registration, against each baseline. The difference is tested with a method registered at stage 2 that allows for year-to-year persistence. Outcomes against each baseline: "lower error", "higher error", "undetermined".
- Coverage: the share of observations inside the stated range against the share the range claims, tested with the same allowance. A correct 90% range is expected to miss about one year in ten, so single misses decide nothing. Outcomes: "not rejected", "rejected", "no range stated".
- With about 20 yearly points, a projection that tracks the true trend closely will still be hard to tell from the straight line. "Undetermined" is the expected result in that case and is reported as such.
- The direction of each miss is reported.

### B3. Tuning

- For each listed model paper: which observed quantities its own model documentation names as targets when the model was built or adjusted. For multi-model papers, the five models the paper weights or cites most.
- Outcomes per quantity: "used as a target", "not used", "not documented". Agreement with an observation that was a target is not counted as confirmation.

### B4. Energy first

- The planet's energy imbalance from satellites is compared with the same quantity from ocean heat measurements. The comparison of the change over time has been published (section 10); this check repeats it from the public data and tests whether it holds.
- The mean level cannot be compared, because the satellite product's level is set from ocean data (section 10). Its outcome is fixed now: "not independent".
- The change over time is compared over the longest common period. How each trend and its interval are computed is registered at stage 2. Intervals at different levels are converted to one level assuming normal errors, and the report says so.
- Outcomes: "agree, and the change differs from zero", "agree, but zero change is not excluded", "disagree". The report gives the smallest disagreement the two records could have shown.

### B5. The named processes

- Sources, fixed at stage 2 by rule: for each process, the work the 2021 report cites for its size; plus the most-cited paper in OpenAlex that argues for a larger effect, found with a registered search string. Both are read and both are reported.
- Processes that act as a forcing (solar magnetism, cosmic rays, hydrates through methane) are compared with the change in total human-caused forcing over the same period, as the 2021 report states it; the value is read from the report at stage 2. A heat source (mantle heat) is compared with the heating rate from the Earth heat inventory for 1971 to 2020 (section 10). The threshold is one tenth of the comparison figure in each case.
- "Change" is taken over 1971 to 2020 where the process's record covers it, as the mean of the last 11 years minus the mean of the first 11, so that the solar cycle averages out. Where the record is shorter, the period used is stated beside the result. "Upper bound" is the upper end of the source's stated range.
- Which source decides: "evidence for the view" needs the range from the report's own source to lie above the threshold. A single paper arguing for a larger effect cannot produce it; where the two sources disagree in sign or by more than their ranges, the result is "undetermined" and both are shown.
- Mantle heat: the level is reported as well as the change. A steady source is already part of the balance and cannot by itself produce a growing imbalance; only its change is compared.
- Hydrates: they act through methane in the air, which is measured. The question becomes whether measurements bound the hydrate share of the methane rise.
- Oceans: ocean heat uptake is most of the imbalance itself, so the ocean cannot be compared with it as an outside source. The test is the sign: if measured ocean heat content rose over the period, the ocean took heat up and did not supply the surface warming. Outcomes: "ocean gained heat", "ocean lost heat", "not resolved".
- "The weight the report gives it" is the value in the 2021 report's forcing assessment for that process, or "none given".
- Expected: cosmic rays and solar magnetism beyond its measured irradiance effect have no agreed measurement in W/m2 and will probably end "undetermined".

### B7. How far back

- For each listed reconstruction: the stated error, the time resolution, and what it cannot resolve. Reported as a table.
- Coverage: where the paper publishes reconstructed values for instrumental years that were withheld from its calibration, the share inside the stated interval is tested against the stated rate with a method registered at stage 2 that allows for persistence. Outcomes: "not rejected", "rejected", "too few withheld values" (fewer than 30), "does not apply" where no withheld values are published. Refitting a reconstruction on half its data would test this study's refit, so it is not done.
- Agreement: independent reconstructions of the same quantity are compared. Two count as independent only if they share no proxy records. Outcomes: "agree within stated intervals", "disagree", "not independent".
- Limits stated beside every B7 result: proxies are often chosen for agreeing with instruments, which makes coverage look better than it is; most large reconstructions share proxies, so "not independent" will be common; and neither measure reaches changes slower than the instrumental record is long.

### B8. More than temperature

B2 is repeated for rainfall, ice extent and sea level where a projection drawn under rule 9 reports them, with the same baselines and outcomes.
