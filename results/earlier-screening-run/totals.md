# Earlier screening run: totals

Recounted from the result files on 2026-12-30. This run came before the study and is not part of it. It is paused and unfinished, and it says nothing about any paper.

A tool that looks for the output of known random number generators (rngdetect 0.2.0, by the Metascience Observatory) was run on public datasets. The question was how often it reports a match by chance.

## Main run

| Part | Dates (UTC) | Files screened in full | Sequences in them | Files stopped by the 6-hour limit | Sequences in those | Matches |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 22 to 26 December 2026 | 87 | 89,184 | 2 | 10,000 | 0 |
| 2 | 28 to 29 December 2026 | 227 | 99,146 | 3 | 9,042 | 0 |
| Together | | 314 | 188,330 | 5 | 19,042 | 0 |

That is 319 different files and 207,372 sequences. The sequences in the five stopped files were extracted, and an unknown share of them was screened. 76 of the 319 files held no usable sequence. 1,085 files of the sample are still to be screened.

## Pilot, 21 December 2026

20 of the sampled records, 121 files, with a limit of 10 minutes per file. 106 files were screened in full (12,185 sequences, no match). 15 were not: 14 reached the limit and one failed. One of the stopped files gave the only match so far, 11.1 bits over the expected chance level where the tool reports from 10 bits. It was made against the random-seed index, so it is a chance match. That file has not been screened again yet.

## What the words mean

- Sequence: one run of numbers that the tool extracts from a file, such as a column of a table. Where a file held more than 5,000, a fixed random 5,000 were kept in the main run.
- Random-seed index: number streams made from randomly drawn seeds that nobody would have typed. A match against it can only be chance.
- Sample: 200 records drawn at random from the Zenodo datasets that contain a CSV file and match the search word "climate". Records whose title, keywords or description mention people as subjects were left out.

The result files and the ids of the sampled records are kept by the project and are not published. Whether the sample holds data of a paper on the study's list was checked on 31 December 2026: see `results/headline-listing-2026-12-31/totals.md`.
