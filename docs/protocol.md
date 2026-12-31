# Study protocol, stage 1: an open reproduction of foundational climate papers

Draft 0.16, 2026-12-30. It has no date stamp yet and binds nothing until the operator approves it and it is registered. No listed paper's data has been opened for this study.

How this draft came about. Drafts 0.1, 0.2 and 0.6 tried to fix every check of the study at once and each had a round of independent review (`docs/reviews/`). Every round found faults that held up, mostly in the tests of the operator's views and the calibration of the data consistency checks. On 2026-12-30 the operator decided to register a smaller first stage and to design each remaining check as its own stage. Recomputation and raw against adjusted came through the earlier rounds largely intact; the traced selection rule and the narrowed labelling check are new in this stage. The designs set aside, with their known faults, are in `docs/later-stages.md`. Drafts 0.7 to 0.10 each had a review round of their own, and draft 0.12 had one at a higher bar, where a point counted only if it could change a published outcome or a sentence was false. The faults they found were narrower each time and sat mostly in the tolerance for "close" and in the sensitivity measurement; this draft answers them. It also takes in what a trial of the first pilot's code on made-up inputs showed (`docs/trial-2026-12-30.md`).

## 1. What is asked

This is an open science exercise: published results are reproduced from public data and code, and the working is shown. Two questions are answered and reported separately for every paper.

- Track A: can the published numbers be reproduced from the public data and code, and how much of each result comes from corrections to the data?
- Track B: what stands behind the numbers, and how far do they carry the conclusion drawn from them?

A paper can do well on one track and poorly on the other. There is no combined score and no ranking of papers. Every statement in a report is about the listed papers only; a handful of papers cannot stand for a field.

Stage 1 covers the paper list, two Track A checks (A1, A2) and one Track B check (B6), on the two pilots first.

## 2. Who does what

- The operator owns the study. The operator holds the view declared in section 3, and so does not propose labels, tolerances, readings or individual traces; at each registration the operator accepts or rejects the whole package. The operator does decide how the work is run: budgets, when to stop, when a post goes out, and the go for any step that this protocol says needs one. The operator also chose between selection approaches after the dry run, which is declared in 4.2.
- The analyst is the lead AI session. It writes and runs the checks.
- The planter is a separate AI agent that plants faults and holds the key to them. It takes no other part.
- The two labellers are separate AI agents on two different models. They share training and are less independent than two people would be; every label they disagree on is published.
- There is no outside reviewer. The operator decided on 2026-12-30 to run the study solo and to keep the door open instead: anyone may rerun any step from the public record and report what they get (section 6). Every report says plainly that no specialist reviewed the protocol.

The analyst and labellers are language models trained on the climate literature. They already know roughly how some of these checks came out for others; it is widely reported, for example, that the main temperature records have been recomputed independently. That prior knowledge is declared here. Freezing code and readings before the data is opened limits its effect and does not remove it.

## 3. The starting position, declared

The operator is sceptical of long-range climate projection. The position has five parts:

- V1. Energy balance is a better yardstick than temperature.
- V2. Modelled quantities, CO2 forcing first, are presented with the weight of measured ones.
- V3. Slow or non-linear processes (mantle heat, solar magnetism, cosmic rays, hydrates, oceans) are underweighted.
- V4. Evidence older than instruments is weaker than presented.
- V5. Long-range projections are not reliable.

Stage 1 looks for evidence on one of them, V2, through check B6, which can only count in one direction (section 5), and its reading is fixed in section 5. The other four each need a test of their own, and three rounds of review showed that such tests are easy to get wrong in either direction. Each will be designed, reviewed and registered as a later stage. Until a view has a registered test, no report of this study says anything for or against it.

Two things are known already from the providers' own documents. They are background, stated so that no reader takes the energy pilot for more than it is, and they are no finding of this study. The satellite record of the planet's energy imbalance has its mean level set from ocean heat data by its provider (section 8), so the level is not an independent confirmation; only the change over time can be compared between the two. And the published comparison of that change has a wide interval (section 8).

## 4. Which papers

### 4.1 The rule: trace the report's own numbers

The papers are the ones the 2021 Working Group I (physical science) report of the Intergovernmental Panel on Climate Change (IPCC) itself gives as the source of its headline numbers.

1. The argument is split into eight links, each fixed here as one quantity:
   - Energy imbalance: the Earth's energy imbalance, as a heating rate.
   - Ocean heat: the change in global ocean heat content.
   - Climate sensitivity: the equilibrium climate sensitivity, best estimate and range.
   - CO2 forcing: the radiative forcing from the rise in CO2.
   - CO2 record: the atmospheric CO2 concentration in the latest year the report gives.
   - Temperature record: the change in global surface temperature since 1850 to 1900.
   - Past climate: the comparison of present global temperature with periods before instruments.
   - Projections: the projected change in global surface temperature by the end of the century.
2. For each quantity, the two labellers independently look for the first statement, in document order, that gives the quantity as a number, in this order: the report's Summary for Policymakers, then its Technical Summary, then the executive summary of the chapter that treats the subject. The first of the three that has such a statement is used, and the trace records which. Where a statement gives several numbers for the quantity, the first is used. If none of the three has one, the link is reported as "no stated number" and is left empty; a different quantity is never put in its place.
3. From the statement, each labeller goes to the chapter sections it points to: the linked sections of a Summary for Policymakers statement, or the sections a Technical Summary or executive summary statement names. There the labeller finds the passage that states the same number: a sentence, a table, or a figure caption. "The same number" means the same quantity and period, equal to the statement's number after rounding to the statement's digits. The sections are searched in the order the statement lists them and the first such passage is used. Where that passage points to another section of the report instead of to papers, the pointer is followed, at most twice. If no cited work is reached after that, the link is reported as "no cited source" and is left empty.
4. The candidates for the link are the works that the passage names as giving the number or as an input from which the number was computed, including a table's source column, caption and footnotes. A work cited in the same passage for something else is recorded and is not a candidate. A work is a candidate only when both labellers mark it as a source. A link where neither labeller marks any work is reported as "no candidate: the passage gives no source for the number". A link where one or both mark works and none is marked by both is reported as "sources not agreed". Both are left empty.
5. A candidate is eligible if it is a peer-reviewed paper that reports a quantitative result of its own or defines a dataset. Reviews, assessment reports, textbooks, and papers that only describe an experiment design or a scenario are not eligible. A paper that is both a review and a new quantitative estimate is eligible. A candidate is dropped only when both labellers say it is not eligible, and every drop is recorded with its reason. A link whose candidates are all dropped is reported as "no eligible source" and is left empty.
6. Successive versions of one record are one family. Two works are grouped only when both labellers group them. A paper with no later version is its own family and is the paper checked. The paper checked is the newest paper of the family that states a result about the climate system, as found in the provider's own list of references for the record on the day the list is drawn, even where it is newer than the report; earlier papers are read as background. Which input version A1 uses is set in section 5.
7. Every eligible family of a link is on the list, up to six per link (operator, 2026-12-30: all sources are checked, in a reasonable number per case). Where a link has more than six, the six are taken in this order: first the family both labellers name as the main source of the number, then by the citation count, on the day the list is drawn, of the family's most-cited member among the works the passage cites, then by the earlier publication date. Where both labellers name no main source, and two further labellers working apart list the same named lines of evidence for the number in the same order (such as the rows of a summary table), the six are spread across those lines instead (operator, 2026-12-30). First come the families that both labellers record as cited in the first passage, before any pointer is followed, in the ordinary order. Then comes the most-cited remaining family of each line in turn, in that order of the lines, until six are taken; a tie goes to the earlier publication date. A family belongs to a line only when both labellers put it under that line alone, and a line with no such family is skipped. If the lines run out before six are taken, the remaining places are filled in the ordinary order. In every other case the ordinary order applies. The count comes from OpenAlex; if OpenAlex does not answer that day, Crossref's count of citing works is used for every family in the list, and the list says which source was used.
8. A family that is a source for two links is listed once and counts for both. An empty link stays empty. In the report of each link, the families are given in the order of rule 7, and each family's role in the number is stated: the main source, or which component it supplies.
9. A formal Comment on a listed paper, and the Reply to it, belong to that paper's record and are read with it.
10. A listed paper whose data or code is not public stays on the list and is reported as "could not be checked", with what is missing and where it was looked for. No family is added in its place, since every eligible family of the link is already listed.

The list therefore has at most forty-eight families. The two pilots (4.4) are checked in addition if the trace does not reach them. Where the two labellers trace a quantity to different statements or passages, both traces are recorded and two fresh labellers, who did not make either, each choose between them against the report's text. If they agree, that trace is used and the first two labellers both mark the sources in its passage. If they do not, or if both find both traces wrong, the link is reported as "trace not agreed" and is left empty. No paper carries a side label anywhere in the study's files. A paper critical of the mainstream view enters the same way as any other: by being cited as a source of the number.

Projections for a later test of V5 are not drawn here. That stage will set its own rule for which past projections are scored.

### 4.2 Tested in the open

An earlier keyword rule was run on the report's reference files on 2026-12-30 (`docs/dry-run-2026-12-30.md`): once from the files alone and once more with OpenAlex, which refused every keyless request that day because the shared daily allowance for such requests was spent, so both runs gave the same counts. One drafting fault was fixed before the run and before any result was seen: phrases match from the start of a word. The rule failed. By the analyst's reading of the titles, in six of eight links the top-ranked work was off the link's topic; the labellers did not vote on these. The paper that defines the Earth heat inventory was in the pool and unmatched.

The traced rule replaces it. A first draw under that rule, on 2026-12-30, took only the most-cited family of each link, and for two of the five links with sources that was a paper supplying one component of the number while the paper that assembles the number came second. The operator then decided that every eligible source is checked, up to six per link. For one link, climate sensitivity, the report gives the number as its own assessment from four lines of evidence and both labellers found no main source among 37 agreed sources. Six by citation count would have taken three papers already listed under CO2 forcing and covered the four lines unevenly, so the operator decided that such a link is spread across the lines (rule 7). A fresh reviewer then read the new wording for ways it could be steered, and four points were fixed before the draw: which works come first, who names the lines, what happens when the lines run out, and a clause on shared papers that was removed. All three changes were made after seeing the output of the rule they replace, and each output is kept in the record. The traced rule was chosen by the operator, on the analyst's recommendation, after both had seen which works the keyword rule ranked first. That is declared here: the choice of rule was not blind to the first rule's output.

The traced rule involves reading and judgement, so it is checked in public:

1. Every trace is written down: the quantity, the statement and where it is, the section, the passage (quoted briefly, with its location), and the works it cites with their role.
2. The traces and the resulting list are posted as a log entry at least 14 days before stage 1 is registered.
3. Anyone can point out a wrong trace. A correction is judged against the report's text by two fresh labellers who did not make the trace; it holds when both agree, and then the list changes and the change is recorded.
4. After stage 1 registration the list does not change. A trace shown to be wrong after that is published as a dated correction: the listed paper's results stand and are marked "listed by a faulty trace", and the paper the correct trace reaches goes to the follow-up list.

### 4.3 Sources

- The report's text is read on the IPCC website through the operator's browser, because the site refuses automated requests and this study does not work around that. The text of the summary, the technical summary and seven chapters was saved that way on 2026-12-30, with checksums, so that both labellers read the same words and a trace can give a line.
- The report's own reference file per chapter, downloaded the same way on 2026-12-30 (twelve files, 16,786 entries, 13,206 distinct works after matching by DOI or, failing that, by title), is used to turn an author and year in a passage into a full reference and DOI.
- Whether the IPCC's terms allow these files to be redistributed is checked before anything is deposited; if not, the checksums and the scripts are deposited.
- Citation counts for the ranking come from OpenAlex, or from Crossref under rule 7.
- Earlier reports are not used.

### 4.4 The two pilots were chosen first

The NASA temperature record (GISTEMP) and the energy imbalance record were chosen as pilots before any rule was run: the first because its code and inputs are public, the second because it is closest to the physics in question. They are reported as pilots whatever the rule selects, and the report says whether the trace reaches them. The second pilot is a pair of records, the satellite record and the Earth heat inventory. In stage 1 each record's own headline numbers are recomputed; the comparison between the two belongs to a later stage.

For a pilot the trace does not reach, the paper is chosen by rule 6 and its headline numbers by the listing rule of A1. Both are named in the stage 1 registration. Section 5 says what is done when the paper's abstract holds no headline number.

### 4.5 What this rule cannot do

- It inherits the report's own choice of sources. A finding here says nothing about work the report did not cite.
- A headline number in the report is often an assessment that combines many papers. Checking each source says whether its own numbers can be reproduced; it does not by itself say how the report combined them.
- Finding the passage is a judgement. Two labellers, a written trace and public correction limit the room for steering and do not remove it.
- The report's sources are mostly recent. The rule finds what the assessment rests on today, which is often a current dataset, and seldom the historically first paper.

## 5. The stage 1 checks

Every check ends in one of its listed outcomes, or in "does not apply" (with the reason), or in "could not be checked" (data not public, code not public, format not readable, version not recoverable, or over the registered budget).

Registered with stage 1, before any listed paper's data is opened: the list; the headline numbers of each paper; the code for A1 and A2, which may first be tried on the providers' published sample or test files and on file formats, never on a listed paper's values; the tolerances below; the order in which papers and checks are run; the compute, token and session budget; and the scope statement (section 6).

### A1. Recompute the headline numbers

- The headline numbers of each paper are listed by the two labellers: numbers in the abstract that state a result about the climate system, each with its published value, its stated uncertainty and level if any, and the page. Numbers that state the link's quantity come first, then the others in order of appearance, at most ten in all (five until 2026-12-30; see the clarifications below). The bounds of a stated range count as headline numbers. Grid sizes, counts, resolutions and bare uncertainty figures do not. A number is listed only when both labellers list it. Numbers readable only off a figure are not used. Four clarifications were added on 2026-12-30, after the two labellers had listed the numbers once and differed on 10 of 37 papers (operator's decisions; this is a rule change made after seeing output, and the first listing is kept on file): (a) the bounds of an interval printed around a central value count as headline numbers of their own, as the bounds of any stated range do, and are listed directly after their central value; (b) a number states the link's quantity when it is a value of that quantity, a share of it, or a quantity the abstract expresses in terms of it; (c) the abstract is the journal's own abstract as the publisher's record gives it (through Crossref, OpenAlex or the publisher's page), never a plain-language summary or a significance statement, and the source is recorded for each paper; (d) values the abstract gives for an earlier version of the paper's own dataset are listed, and so are dates and ages of events; values the abstract attributes to other works are not. After the second listing (34 of 37 papers identical) the operator raised the limit from five to ten, because with every bound and share listed the limit of five cut results in an order the two labellers did not always share; this too is a rule change made after seeing output, and the second listing is kept on file.
- A listed paper or pilot with no such number has no A1 outcome ("does not apply"). A2 and the sensitivity measurement are then run on one number taken from the record's published global annual series: the mean of its last ten complete years minus the mean of its first thirty years, or for a series shorter than forty years, the mean of its last five complete years minus the mean of its first five. The unit is the series' own published precision. B6 gives that number a label and no reading for V2, since no abstract states it. Where the record has no such series, A2 and the sensitivity measurement "do not apply".
- Where a paper has several headline numbers, the sensitivity measurement uses the first listed.
- The unit, used throughout this section, is one unit of the last published digit of the headline number. A number printed without a decimal point is taken as exact to its last digit, zeros included, unless the paper states its precision or qualifies the number with "about", "around", "roughly" or "approximately"; then the unit is one unit of its last non-zero digit.
- Where the authors' code is not public (operator, 2026-12-30): if the paper states its computation plainly, as an average, a sum, a difference or a straight-line trend over stated data and a stated period, this study writes that computation itself, registers the code with stage 1 before the data is opened, and reports the result with the same three outcomes under the heading "recomputed with this study's code from the published product". Both labellers must agree that the paper states the computation plainly. Anything more involved is "could not be checked: code not public". 
- Level 1: the authors' code on the authors' inputs. The report states the product level where the recomputation starts. For a satellite record that is the published gridded product, where the provider does not publish the processing before it; if that turns out to be wrong for a record, the starting level is moved and the report says so.
- Inputs: the version the paper used where the provider archives it; otherwise the current version, with the result labelled "later data". "Could not be checked" for a version applies only when no version at all can be read.
- Where a provider ships the results of its own run with its code, as the first pilot's does, Level 1 starts there: the shipped code is run on the shipped inputs and the output is compared with the shipped results. Outcomes: "matches the provider's shipped results" (every published figure equal), or "differs from the shipped results", with where. This comparison is run and reported whether or not the paper has a headline number, and is handled as a "differs" when it differs. A year at the end of the output that is empty only because the run was made in a later calendar year does not count as a difference.
- Every Level 1 run is made in two environments (two compilers, two interpreter versions or two machines), and its date is recorded, since some code depends on the current year. A method that draws random numbers is run with five recorded seeds in each. If the runs differ from each other by more than one unit, the outcome is "varies between runs", with the spread, and both the spread and the published value are stated without a further label. Otherwise the recomputed value is that of the reference run: the first environment, with the first seed. The reference environment and seeds are registered with stage 1.
- Level 1 outcomes on the paper's own input version. The recomputed value is rounded to the published number of digits and then compared: "reproduced" when equal; "close" when it differs by one unit; "differs" otherwise. The unrounded value and the relative difference are always given beside the label, because one unit is a large step for a number published to one digit. The published uncertainty plays no part.
- A "differs" is first treated as this study's own error. The input version, the build and the run settings are checked against the paper and the provider's notes for every outcome, and the report lists what was checked. What is then reported is "differs, cause found" with the cause, or "differs, cause not found", which is handled as an item that cannot be explained (section 6).
- Outcomes on later data: "consistent with later data" when the new value lies inside the published interval at its stated level; "moved with later data" otherwise; "no interval published" where there is none. The report gives the width of the interval beside this outcome, because a wide interval is consistent with almost anything.
- Level 2, GISTEMP only: an independent implementation written from the paper's description. Its result is reported as a difference between two implementations, in the paper's units, and is treated as this study's own error until shown otherwise. Level 2 is a description and has no outcome label.

### A2. Raw against adjusted

- The headline number is computed twice with the same method: from the inputs as adjusted and from the least-processed inputs the provider publishes. Both sets of inputs are of the same date, stated in the report; where the provider keeps no dated versions, both are downloaded on one day and A2 is labelled "later data". The report states what "least processed" means in each case.
- Every adjustment step is listed, the provider's and the paper's own, with whether a published paper or public code documents it.
- The effect of a step is the headline number with every step applied, minus the headline number with that one step removed and all others kept. A step is removed by the code's own parameters or by swapping an input file for its unadjusted version, never by editing the code. Where the published code or files do not allow a step to be removed, that step is "could not be checked" and the total effect of all steps together is still reported.
- Outcomes per step: "documented" or "no documentation found". The places searched are registered with stage 1: the paper and its supplement, the provider's documentation pages and technical reports, the comments in the public code, and the works those places cite for the step. The effects of single steps need not add up to the total, and the report form says so.
- A second outcome compares this study's effect with one the provider or paper states, and only when the stated effect is for the same quantity, period and input version: "agrees with the stated effect" (inside its stated uncertainty, or where none is stated, within one unit of the headline number), "differs from the stated effect", or "no comparable effect stated". A "differs from the stated effect" is first treated as this study's own error and checked as in A1.
- The size of an adjustment is described and is never a fault. A correction can be many times larger than the final uncertainty and be well founded.
- Where only part of a record can be compared, for example land stations without the ocean data, the result is labelled partial. The report then says that the parts can differ in sign and that the partial figure is not the effect of adjustments on the whole record.

### How small a change the recomputation can see

A recomputation that would not notice a changed input proves little. This is how the rule "each check is proved on planted faults" is met in stage 1. It tests the recomputation as a whole. It does not test the single-step effects of A2, and B6 is a reading by two labellers; its safeguard is that only labels both agree on count.

For each paper, after the reference run on the real input:

1. A control copy of the input with no change is run in the reference environment with the reference seed. It must return the reference run's value exactly. If it does not, the measurement is not valid for that paper and the report says so.
2. The planter alters copies of the whole input that the headline number is computed from. In each copy a tenth of the input series, chosen at random (at least one; for a gridded product a series is a grid cell), is shifted by one constant, with one sign for the whole copy, from the midpoint of the headline number's own period onward (for the series number of A1, the midpoint of the whole series). A headline number that is not computed from time series has no sensitivity measurement ("does not apply"). A step inside that period is used because a shift that is constant over the period cancels in anomalies and in rates.
3. For each of three targets, a movement of the headline number by 0.5, 2 and 10 units, and for each of five random choices of series, the shift is scaled by rerunning until the headline number has moved by the target to within a tenth of it. After eight reruns without reaching it, the outcome for that copy is "target not reached".
4. Published per target: the shift per series that was needed, as the middle value and the range over the five choices, in the input's own units, and how many copies did not reach the target.
5. What this shows is how large a change in a tenth of the input is needed to move the result by a given amount, and that the code responds to its input at all. It is reported beside every A1 and A2 result under that description. It is a description with no pass mark.
6. If a fault in the code forces a change after the reference run, that run and these runs are repeated and both sets of results are published with the reason.

### B6. Measured, calculated or modelled

Every headline number gets a label from the two labellers, working from the methods section. A number built from several components is labelled per component, with each component's share of the number where the paper gives it. The number's own label is that of the components that together make up more than half of it. Where the shares are not given, where no label has more than half, or where the components do not simply add up (a difference of large terms, a ratio), the number is "mixed".

- Measured: an instrument reading with its calibration and documented corrections.
- Derived: computed from measurements by stated arithmetic or statistics. The method's free choices, such as an interpolation radius, are listed and do not change the label.
- Calculated: computed from physics that has been validated in the laboratory, such as the absorption of radiation by a gas. The report gives the validation and its stated uncertainty.
- Modelled: the value itself is the output of a climate model or of a reanalysis, or is computed from such output. A step that only uses a model as an aid, such as filling gaps or a minor correction, is listed and leaves the label derived.

Each calculated or modelled number is traced to the measurements under it, saying where the chain reaches a measurement and where it does not. CO2 forcing is done first.

The reading for V2 is deliberately narrow. Two texts are read for each number: the paper's abstract, and the report statement that the trace found for the link. The report statement is read only for a paper the traced passage cites, and only where the statement's number is that paper's number under the rounding rule of 4.1; for a newer paper of the family, or a pilot the trace does not reach, only the abstract is read. In each, the labellers look for one of these forms applied, in the same sentence and without a negation, to that value for its own period: "observed", "observation of", "observations of", "measured", "measurement of", "measurements of". "Measured relative to", "measured as" and "measured in" state a baseline or a unit and do not count. Both labellers must agree that the form is there and what it applies to. Any other wording is recorded and carries no weight.

- "Worded as measured": the number's label is calculated or modelled, and one of the forms is applied to it in either text. This is evidence for V2, for that number.
- "No such wording": the label is calculated or modelled, and neither text applies one of the forms. This is no evidence either way.
- "Does not bear on V2": the label is measured, derived or mixed.
- "Labellers disagree": on the label or on the wording; no reading.

Results are reported per number and per report statement, as counts. Stage 1 can find evidence for V2 and cannot find evidence against it; the report says so wherever the counts appear. Stage 1 gives no verdict on V2.

## 6. How results are read and published

- Every paper gets the same report form, in the same order, whatever the outcome. Each outcome of a check gets the same prominence.
- Each result is published when its check closes. Checks are run in the registered order, and posts go out in that order except that one which waits can be overtaken. Every post passes the posting guard (`docs/posting-guard.md`, adopted 2026-12-30): its numbers are traced to sources, its wording is checked, and a critical post gets the two reads the guard sets: a cold reader asked what it says or implies about the authors, and a fresh reviewer for unfounded or sensitive claims. A critical post is the start of the thread, any post that reports "close", "differs", "differs from the stated effect", "varies between runs", "moved with later data", "no documentation found", "worded as measured", a partial result, "could not be checked" or an open question, and the final report. The guard and the operator can delay a post or have its wording changed; the outcome label and the numbers of a registered check cannot be changed or cut by them, and each use of this is logged. Neither can cancel a result: a post that waits is listed in the log as waiting, with the reason and nothing about what was found, does not hold up the ones behind it, and is published within 7 days of its check closing (operator, 2026-12-30). On day 7 it goes out with any line still in dispute cut, the label and numbers kept. By registering a stage the operator gives the go, in advance, for every result of that stage to be published by day 7 at the latest (operator, 2026-12-30). A number that fails the guard's source check, or a suspected error of this study's own, reopens the check instead and the 7 days start again when it closes. Posting pauses while a reported fault in an earlier post is checked, and the 7 days do not run during a pause. If a recheck shows the result itself rests on this study's own error, the check is reopened, rerun and published with both results and the reason. All results appear again in the final report with the code and the sensitivity results.
- A single "differs" is reported as that and nothing more. No report says anything about anyone's intent, competence or honesty, and no individual is discussed; papers are cited in the normal way. Findings are about numbers and files, worded as what was done and what was obtained.
- An item that cannot be explained, such as a Level 1 "differs, cause not found" or an adjustment step with no documentation found, goes to the operator first and is then posted as an open question: what was observed, where, and which ordinary explanations were ruled out and how. Authors and data providers are not contacted separately, before or after; this is open science, and they can answer in public like anyone else. An answer that comes is posted with the outcome. The final report lists every open question and whether it was answered.
- The record is open for verification. The code, the sources of every input and every result are public, and anyone may rerun a step and report the outcome. A reader's result is used only after this study has rerun it from the reader's stated steps and obtained the same thing; until then it is recorded as a reader's report. The number of reader reruns per step is published, so that silence is not mistaken for confirmation.
- A reader's result cannot add a paper or a check to the registered study. One that shows a fault in this study's code or tolerance leads to a dated correction: the result is published under both the old and the corrected value, with the reason. A faulty trace is handled as in 4.2.
- Scope, registered with stage 1: the listed papers, checks A1, A2 and B6, and the two tracks are in. Other papers, other checks and any verdict on the field are out. When the stage uses its budget without closing, moves to a question outside the scope, or fails twice at the same obstacle, work on it stops and the operator chooses: stop, extend once with a new limit, or move the question to a follow-up list. Stopping is published with its reasons, as loudly as any result.
- Any other change after registration is a dated amendment with its reason and a statement of what data had been seen.
- Each registered text is reviewed at three levels by AI reviewers with no stake in it: a cold read, an adversarial review and an evidence check. No specialist reviews the study, and every report says so.

## 7. Later stages

Each of these is designed when its turn comes, starting from `docs/later-stages.md` and its list of known faults, reviewed at three levels, and registered before its data is touched. Each registration states what data had been seen by then, which after stage 1 will include the pilots' inputs.

- Data consistency checks and the generator match check, with their planted-fault calibration.
- The energy comparison between satellite and ocean records (V1).
- Leaving data out.
- Projections against later observations (V5), and the same beyond temperature.
- The named slow processes (V3).
- Evidence older than instruments (V4).
- Model tuning.

They are taken up in the order listed. Stage 1 is registered before any listed paper's data is opened. A later stage cannot say that: its registration states exactly what data had been seen.

## 8. The two pilots

Facts here are from pages opened on 2026-12-30. No data file of either pilot has been opened.

### GISTEMP

- Current version: GISTEMP v4, from NOAA's GHCN v4 station data and ERSST v5 ocean data (https://data.giss.nasa.gov/gistemp/).
- The code is public (https://data.giss.nasa.gov/gistemp/sources_v4/). The archive served there on 2026-12-30 under the name "gistemp4.0.tar.gz" is 644 MB, where the page said about 80 KB as read on that day (no copy of the page was saved), and holds Python programs in a folder "gistemp4.1" together with the provider's inputs, intermediate files and results from a run of its own. Its README describes the code as the provider's revision of a Python rewrite of GISTEMP and does not state how closely it agrees with the earlier Fortran programs. Only the programs, documents and editor settings files have been unpacked; the data inside stays unread until stage 1 is registered.
- NOAA publishes the station data unadjusted (files marked "qcu") and adjusted (marked "qcf") (https://www.ncei.noaa.gov/pub/data/ghcn/v4/readme.txt). GISTEMP uses the adjusted files (https://data.giss.nasa.gov/gistemp/faq/). So A2 can be run for the land stations. Whether the ocean data can be had unadjusted is not yet known; if it cannot, A2 for GISTEMP is partial.
- The stated 95% uncertainty of the global annual mean is near 0.05 C for the last 50 years and 0.15 C in 1880 (https://data.giss.nasa.gov/gistemp/uncertainty/quantification.html). That page says a more recent ensemble analysis has replaced the one behind these figures. The record's home page names the paper to cite as Lenssen and others 2024 (doi:10.1029/2023JD040179), whose intervals are the ones used.
- An independent rewrite of the code exists for the earlier GHCN v3 inputs; its last change on GitHub is from 2015 (https://github.com/ClimateCodeFoundation/ccc-gistemp). Level 2 of A1 is written fresh.

### The energy imbalance record

- The satellite product is NASA's CERES EBAF, edition 4.2.1 for the top of the atmosphere (https://ceres.larc.nasa.gov/documents/DQ_summaries/CERES_EBAF_Ed4.2_DQS.pdf).
- Its mean level is set from ocean data. The provider's summary gives a net imbalance of about 4.3 W/m2 for an unadjusted CERES product against an expected ocean heating rate of about 0.71 W/m2, and says the fluxes are adjusted within their ranges of uncertainty to remove the inconsistency. The data page says "The TOA net flux is constrained to the ocean heat storage" (https://ceres.larc.nasa.gov/data/).
- The published comparison of the change over time says that satellite and in-situ observations "each yield statistically indistinguishable decadal increases" from mid-2005 to mid-2019 of 0.50 +/- 0.47 W/m2 per decade (5% to 95%) (abstract, https://api.crossref.org/works/10.1029/2021GL093047). The two separate trends are in the paper's body, which has not been opened yet.
- The Earth heat inventory, most of which is ocean heat, reports a heating rate of 0.48 +/- 0.1 W/m2 for 1971 to 2020 and 0.76 +/- 0.2 W/m2 for 2006 to 2020, with data at the World Data Center for Climate (https://essd.copernicus.org/articles/15/1675/2023/). The level of those intervals, and whether code is public for either paper, are not yet known.

## 9. The date stamp

Each stage is frozen as a signed tag in the project's repository and as a registration at the Open Science Framework, public at once. A registration there is a frozen copy that cannot be edited; it can be withdrawn, which leaves a visible record that it existed (https://help.osf.io/article/330-welcome-to-registrations). A Zenodo record suits this less well, because its owner can delete it within 30 days (https://help.zenodo.org/docs/deposit/manage-records/).

## 10. Decisions on record

All by the operator on 2026-12-30.

1. Papers are chosen by tracing the report's headline numbers (section 4), after the keyword rule failed its dry run.
2. The generator match check runs only after an unexplained consistency flag and on the operator's go. It belongs to a later stage.
3. Consistency and generator results are published as totals. The detail of this belongs to a later stage.
4. No outside expert; the study is solo with an open door for verification.
5. What is credible and verifiable is posted. An unexplained item is posted as an open question. Authors and data providers are not contacted separately, before or after; they can answer in public like anyone else. A post that waits does not hold up the others.
6. Registration at the Open Science Framework with a signed tag, public at once.
7. A fresh reviewer reads every critical post for unfounded or sensitive claims, and a line that fails is rewritten or cut; the outcome label and numbers of a registered check stay (section 6).
8. The study is done in the open, and results are published as each check closes.
9. A smaller first stage is registered, and each remaining check becomes its own stage.
10. A post that waits goes out within 7 days. The operator's go for that is given in advance, by registering the stage.
11. Where the authors' code is not public and the paper states a simple computation, the study recomputes with its own registered code and labels the result as such.
12. Every eligible source of a link is checked, up to six per link, in place of the single most-cited one.
13. The B6 outcome is named "worded as measured".
14. A link that the report builds from named lines of evidence, with no main source, has its six sources spread across those lines.
