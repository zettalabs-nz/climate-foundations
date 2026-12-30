# Reviews of the protocol drafts: summaries

This file holds summaries. A helper of the project's lead AI session wrote them from the original reviewer reports; the reports themselves are not reproduced here. The reviewers were AI agents (language models) with no stake in the text. Cold readers started without the project's background; other reviewers were given parts of it. No human specialist has reviewed the protocol. Three kinds of review were used. In a cold read, a reader with no background says what is unclear. In an adversarial review, a reviewer looks for ways the rules fail or can be steered. In an evidence check, sourced facts and numbers are checked against their sources; not every round's check reached every fact. The original reports are kept by the project and are not published, because they contain local file paths and working notes. All eight rounds took place on 2026-12-30.

Names used below. V1 to V5 are the five parts of the operator's declared starting view. A1 is the recomputation of a paper's headline numbers, A2 compares raw with adjusted inputs, and B6 labels each number as measured, derived, calculated or modelled. Evidence checks list "most serious" points and do not use the must-fix label.

## Draft 0.1

Reviews run: cold read, adversarial, evidence check. Must-fix points: adversarial 9. The cold read named four serious problems and the evidence check 8.

What the reviewers found:

- Selection by matching phrases in titles would miss its own targets: the titles of the pilot papers for GISTEMP, CERES EBAF and the Earth heat inventory held none of the phrases, while "radiative forcing" would bring aerosol papers into the CO2 forcing link.
- The planted-fault test for the data consistency checks was circular. Untouched copies of one file are identical, so twenty copies are one sample, and zero false alarms in 20 still allows a true rate near 15%.
- A1 judged "reproduced" against the published uncertainty, so the same code giving a result 0.04 C away would pass.
- The tests of the views had no "undetermined" outcome, so low power left a view standing.
- The generator match check had almost no power, and the reviewers advised dropping it or running it only after an unexplained consistency flag.
- The evidence check confirmed most sourced figures and found four statements that the cited page did not support.

What changed:

- Not recorded in the current draft. It says only that drafts 0.1, 0.2 and 0.6 each had a review round and that every round found faults that held up.

## Draft 0.2

Reviews run: cold read and adversarial; no evidence check. Must-fix points: adversarial 10. The cold read listed 9 serious points.

What the reviewers found:

- The view tests were asymmetric. A correctly calibrated 90% range over 20 years has a year outside with probability 0.88, and one such year counted for V5.
- The V1 test repeated a published result, and it counted wide uncertainty as evidence although the protocol's own rule gives "undetermined" for a test without power.
- In the leave-out test, a national network is clustered and the random leave-outs it was compared with are spread, so "depends on" would follow by construction.
- Phrase matching still failed on hyphens and substrings ("analysis" matched "reanalysis").

What changed:

- The current draft records that the keyword selection rule was run in the open on the report's reference files and failed: by the analyst's reading, in six of eight links the top-ranked work was off the topic. A rule that traces the IPCC report's headline numbers to their cited sources replaced it.

## Draft 0.6

Reviews run: cold read, adversarial, evidence check. Must-fix points: adversarial 7, cold read 8; evidence check 9 most serious.

What the reviewers found:

- A test that failed to reject was counted as evidence. A projection whose "90%" range truly covers 60% of years would pass with about 20 points and be recorded as evidence against V5.
- The V1 outcome turned on a confidence level left for later. The published trend of 0.50 plus or minus 0.47 W/m2 per decade excludes zero at 5% to 95% and includes zero at 95%.
- For V3, "evidence for the view" could not occur, because the report's weight for a process came from the same source as the range it was compared with.
- Thresholds of the data consistency checks were calibrated at one size and applied at another: set on 1,000 series, a file of 27,000 stations has about a 75% chance of a flag.
- An unexplained item made the study "wait" with no limit, which could block every later result.
- The evidence check confirmed every sourced fact it could open, and found that no rule combined several results into one per view.

What changed:

- The operator decided to register a smaller first stage (paper selection, A1, A2 and B6) and to design each remaining check as its own stage, registered before its data is used.
- The designs set aside are kept word for word in the later-stages notes, with the faults from these three rounds listed for the stage that takes each check up.
- The generator match check moved to a later stage and runs only after an unexplained consistency flag, on the operator's go.

## Draft 0.7

Reviews run: cold read, adversarial, evidence check. Must-fix points: adversarial 8, cold read 7; evidence check 10 most serious.

What the reviewers found:

- The planted-fault proof was circular: a fault was sized by how far it moved the headline number and detected the same way.
- The tolerance for "close", two units of the last published digit, was too loose for coarse numbers: for a published "1.1 C", 0.9 or 1.3 would be "close".
- A cap of five numbers in order of appearance dropped the heat inventory's 0.76 W/m2, the number that pilot is about.
- The same code on the same inputs can differ between compilers or random seeds, and a "differs" with no cause found would be posted as a result about the paper.

What changed:

- The current draft says the faults found in drafts 0.7 to 0.10 were narrower each time, mostly in the tolerance for "close" and in the sensitivity measurement, and that it answers them.
- "Close" now means one unit after rounding, with the unrounded value and the relative difference printed beside the label.
- Every run is made in two environments, "varies between runs" is an outcome, and a "differs" is first treated as this study's own error.
- The planted-fault proof became a sensitivity measurement, reported as a description with no pass mark.

## Draft 0.8

Reviews run: cold read, adversarial, evidence check. Must-fix points: adversarial 6, cold read 7; evidence check 9 most serious.

What the reviewers found:

- A constant shift of a whole input series cancels in anomalies and in rates, so all 120 planted copies would go unseen.
- When the two labellers traced a quantity to different statements, the earlier one won by rule, even when it was the wrong one.
- "Modelled" had no threshold: an analysis that fills gaps with a model's help would get the label.
- A delayed post had no time limit.

What changed:

- The planted shift is now a step that starts inside the headline number's period.
- Trace disagreements go to two fresh labellers; without agreement the link is "trace not agreed".
- "Modelled" now means the value itself is model output.
- A waiting post is listed in the log as waiting and is published within 7 days.

## Draft 0.9

Reviews run: cold read, adversarial, evidence check. Must-fix points: adversarial 8, cold read 10; evidence check 10 faults.

What the reviewers found:

- The fallback for a paper with no headline number was an annual series of about 145 values, with no single number to compare.
- A random sign per series makes the shifts cancel, so sizes set on one trial copy could be far off.
- "The same number" failed literally: the summary gives CO2 as "410" ppm and the chapter "409.9".
- A link whose candidates are all ineligible, or where labellers mark different works, received a false label.
- "Not documented" would be wrong where the search missed a document.
- The 7-day limit collided with the pause for a reported fault.

What changed:

- The fallback is one defined number from the published annual series, and shifts have one sign per copy.
- "The same number" is defined by rounding to the statement's digits. "No eligible source" and "sources not agreed" are outcomes.
- The A2 outcome is "no documentation found", with the places searched registered.
- The 7 days do not run during a pause.

## Draft 0.10

Reviews run: cold read, adversarial, evidence check. Must-fix points: adversarial 9, cold read 7; evidence check 8 faults.

What the reviewers found:

- The "share of copies seen" was fixed by construction at 0%, 100% and 100%: shifts were scaled to a target, so nothing was measured.
- The control had to equal a mean over two environments and several seeds, which a single run rarely does.
- A step from the midpoint of the record cannot move a rate over a late period, such as the heat inventory's 2006 to 2020 rate.
- A number such as "about 300 ZJ" was taken as exact to 1, so 304 would be "differs".
- On day 7 a post could go out with a number that had failed its source check.

What changed:

- The share was dropped. Published per target is the shift needed, with "target not reached" after eight reruns.
- A reference run (first environment, first seed) is registered, and the step starts at the midpoint of the headline number's own period.
- A number qualified with "about" takes its last non-zero digit as the unit.
- A failed source check reopens the check.

## Draft 0.12

Reviews run: cold read, adversarial, evidence check, at a higher bar: a point counted only if it could change a published outcome or a sentence was false. Must-fix points: adversarial 4, cold read 2 (one of them concerned a working file that is not published). The evidence check gave no count.

What the reviewers found:

- No outcome existed where the data is public and the authors' code is not. Two analysts could then publish different labels for the same paper.
- The first pilot fell between two rules: with no number in its abstract it had "no A1 outcome", while the rule on shipped results gave it one.
- Nothing required both A2 runs to use inputs of one date, so the "effect of adjustment" could include months of data updates.
- "Neither can cancel a result" did not hold while a result could be withheld with no end.
- The evidence check confirmed the trial write-up's run counts and timings; three statements about file sizes and unpacked files were not supported.

What changed:

- Where the authors' code is not public and the paper states a simple computation, the study recomputes with its own registered code and labels the result as such; anything more involved is "could not be checked: code not public".
- The comparison with shipped results is run and reported whether or not the paper has a headline number.
- Both A2 inputs are of the same date, stated in the report.
- A withheld result was logged and counted in every later post. Since then the rule is firmer: a waiting result goes out by day 7, with the operator's go given in advance at registration.

## What the reviews do not cover

- The AI reviewers share training with the AI that wrote the text, so a blind spot of one can be a blind spot of all.
- No specialist in climate science or statistics has read the protocol.
- The reviews were of the protocol text and, in the last round, the trial write-up. No listed paper's data had been opened and no result about any paper existed.
- Drafts 0.13 to 0.15 had no review round. One reviewer read the new part of rule 7 in draft 0.15 and found four points, which were fixed.
- Reviewers advised review by a specialist. The operator decided to run the study solo and to keep the record open for anyone to verify (protocol, section 2).
