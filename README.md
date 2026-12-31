# Climate foundations: an open reproduction of foundational climate papers

This is an open science exercise. Published climate results are reproduced from public data and code, and the working is shown. The plan, the method, the code and every registered result are public, whatever they show.

## The question

Two questions, answered and reported separately for every paper.

- Track A: can the published numbers be reproduced from the public data and code, and how much of each result comes from corrections to the data?
- Track B: what stands behind the numbers (measured, derived, calculated or modelled), and how far do they carry the conclusion drawn from them?

The papers are the ones the 2021 physical science report of the Intergovernmental Panel on Climate Change (IPCC) cites as the sources of eight of its headline numbers: energy imbalance, ocean heat, climate sensitivity, CO2 forcing, CO2 concentration, the temperature record, past climate and projections. Up to six papers are checked per number. Where the report's text names no source paper for a number, that number has no paper and the record says so. Two pilots were chosen beforehand and are checked first: the NASA temperature record (GISTEMP) and the energy imbalance record.

A paper can do well on one track and poorly on the other. There is no combined score and no ranking. "Reproduced" and "could not be checked" are reported as prominently as "differs".

## My starting view

I'm sceptical of long-range climate projection. (In the protocol and the log, "the operator" is me.) The view has five parts, and the protocol declares them (section 3):

- Energy balance is a better yardstick than temperature.
- Modelled quantities, CO2 forcing first, are presented with the weight of measured ones.
- Slow or non-linear processes (mantle heat, solar magnetism, cosmic rays, hydrates, oceans) are underweighted.
- Evidence older than instruments is weaker than presented.
- Long-range projections are not reliable.

That is the reason the paper list, the checks and the reading of each result are fixed in writing before the data is opened. I don't set labels, tolerances or readings; I accept or reject each stage as a whole.

The first stage looks at the second part only, and its check can find evidence for that part and cannot find evidence against it. The protocol says so wherever the result appears. Each of the other four needs a registered test of its own. Until a part has one, no report here says anything for or against it.

## Scope

- In: the listed papers and the two pilots; recomputing the headline numbers (check A1); comparing raw with adjusted inputs (A2); labelling each number as measured, derived, calculated or modelled (B6).
- Out: other papers, other checks, and any verdict on the field. A handful of papers cannot stand for a field.
- Later stages, each designed, reviewed and registered separately: `docs/later-stages.md`.

Findings are about numbers and files, worded as what was done and what was obtained. No report says anything about anyone's intent, competence or honesty, and no individual is discussed. Papers are cited in the normal way. A difference is first treated as this study's own error.

## Where it stands

- The stage 1 protocol is draft 0.16 (`docs/protocol.md`). It has no date stamp and binds nothing yet.
- AI reviewers read the drafts in eight rounds (`docs/reviews/`). No human specialist has reviewed the protocol.
- A first rule for choosing papers, by keywords, was run on the report's reference files and failed (`docs/dry-run-2026-12-30.md`). It was replaced by tracing each headline number to the works the report cites for it.
- The first pilot's public code was run on made-up inputs with a known answer planted in them (`docs/trial-2026-12-30.md`). That says nothing about the real record.
- The traces and the paper list are drafted and not yet published. They are posted at least 14 days before stage 1 is registered, so that anyone can point out a wrong trace.
- Not done yet: registration, and every check.

The dated log is in `log/`. It is the source for every post about this work.

## How AI is used

AI sessions (large language models) write and run the checks, trace and label the sources, and review the texts. Two labellers on two different models work independently, and every label they disagree on is published. I approve each stage and decide what gets posted.

These models were trained on the climate literature and already know roughly how some of these checks came out for others. Fixing code and readings before the data is opened limits the effect of that and does not remove it. Their reviews are no substitute for a specialist's, and no specialist has reviewed this.

## Rerun a step and report it

Anyone may rerun any step and report what they get. Two steps can be rerun today.

The dry run of the keyword rule. Download the twelve per-chapter reference files of the report from ipcc.ch (the file names and checksums are in `checksums/ipcc-ar6-wg1-reference-files.sha256`), put them in one folder, then:

```
python3 -I tools/select_papers.py <folder with the reference files> <output folder>
```

The trial on made-up inputs. It needs Linux, Python 3 with numpy, and the provider's archive "gistemp4.0.tar.gz" from https://data.giss.nasa.gov/gistemp/sources_v4/ (644 MB on 2026-12-30; checksum in `results/trial-2026-12-30-made-up-inputs/provider-archive.sha256`). Make a working folder and export `TRIAL_ROOT` with its path. Unpack only the programs of the archive's "gistemp4.1" folder into `$TRIAL_ROOT/src/code/gistemp4.1`, leaving its "tmp" folder packed. Create a virtual environment with numpy at `$TRIAL_ROOT/venv`, make the folder `$TRIAL_ROOT/tools` and copy `tools/trial/make_synthetic_gistemp.py` into it. The runs used cores 4 to 7; on a machine with fewer cores, export `TRIAL_CORES` with a range that exists, for example "0-3". The five runs, with their result files in `results/trial-2026-12-30-made-up-inputs/`:

```
tools/trial/run_trial.sh A  --stations 600 --seed 1 --
tools/trial/run_trial.sh A2 --stations 600 --seed 1 --
tools/trial/run_trial.sh B  --stations 600 --seed 1 -- -p "rural_designator=global_light >= 0"
tools/trial/run_trial.sh C  --stations 600 --seed 1 -- -s 0,1,3-5
tools/trial/run_trial.sh S  --stations 600 --seed 1 --shift 0.5 --shift-from 1953 --
```

Each run took about 95 seconds and 1.5 GB of memory on four cores. The script stops a run after 30 minutes. Since the runs it has had two changes: it creates its log folder, and the cores are a setting.

To report a rerun, open an issue in this repository with the "Rerun report" form: the step, the commands, the machine and software versions, the inputs and what came out. `CONTRIBUTING.md` says what happens to a report. A reader's result is used only after I have rerun it from the stated steps and obtained the same thing. Until then it is recorded as a reader's report. Readers cannot add papers or checks to the study's list; a fault found in the code, a tolerance or a trace leads to a dated correction.

## What is here

- `docs/protocol.md`: the stage 1 protocol, draft.
- `docs/posting-guard.md`: the rules every post about this work passes.
- `docs/later-stages.md`: checks set aside for later stages, with their known faults.
- `docs/dry-run-2026-12-30.md`, `docs/trial-2026-12-30.md`: the two write-ups named above.
- `docs/reviews/`: summaries of the eight review rounds.
- `log/`: dated entries.
- `CONTRIBUTING.md`: how to take part, and what happens to a report.
- `tools/`, `results/`, `checksums/`: scripts, result files from made-up inputs, the totals of a screening run made before the study, and checksums of files that are not redistributed here.

The provider's code and the report's files are not included.

## Licence

Code in `tools/`: Apache License 2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE). Text and result files: Creative Commons Attribution 4.0 International (CC BY 4.0), see [LICENSE-docs.md](LICENSE-docs.md).

## Citing

See [CITATION.cff](CITATION.cff).
