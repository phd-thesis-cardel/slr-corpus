# Systematic review corpus: mutation testing for RESTful API security

Reproducibility artifact for a systematic literature review on mutation testing
applied to the security evaluation of RESTful APIs, over the publication window
2000 to 2026.

It holds the corpus, the screening decision behind every study, the search
queries, the aggregate tables, and the code that derives them.

## Corpus

| | |
|---|---|
| Records identified | 254: 153 from the database queries, 36 from the update pass, 65 from a citation index |
| Entered the re-screening of 3 August 2026 | 160: 109, 36 and 15 by stream |
| Excluded as outside scope at the re-screening of 3 August 2026 | 46 |
| Removed at the record audit of 24 and 25 December 2026 | 3: one duplicate, two in journals on a predatory-journal list |
| Included | **111** |
| Research-question assignments | 113 |

Per question: RQ1 21, RQ2 17, RQ3 49, RQ4 11, RQ5 15. Two studies answer two
questions each, which is why the assignments exceed the study count. By
provenance: 64 assignments from the database queries, 34 from the update pass,
15 from a citation index.

## Search and selection, stream by stream

**Database queries.** Scopus returned 121 records (18, 27, 44, 3 and 29 for RQ1
to RQ5) and Web of Science 32 (7, 8, 9, 3 and 5), 153 in all. Removing 29
duplicates left 124: 23 came from both databases, four were returned for two
questions, and two are repeated rows of one grant record. Five studies, six
records before duplicate removal, were removed on language. Eight more were
removed at screening and the reason for each was not logged. Two records
returned only by Web of Science entered through the update pass and are counted
there. That leaves 109. The database exports are not redistributed, so a new
run of the queries can be compared with these counts, but the removals cannot
be replayed record by record from this artifact.

**Update pass.** The update pass contributed 36 records. They entered the
corpus on 3 May 2026, when an audit of the review draft against the corpus
found studies that the synthesis cited and the corpus did not hold; all 36 were
already cited in the draft on that date. An automated search of April 2026 had
submitted the term blocks to the OpenAlex, Scopus and Web of Science interfaces
and screened the candidates with a language model. Its stored verdicts cover
1,099 candidates and 14 of the 36 are among them, eight proposed for inclusion
and six marked uncertain. The other 22 carry no stored verdict and no record of
how they were first found, so this stream cannot be reproduced from a query.
The runner of that search and its screening prompt are not part of this
artifact. The `provenance` column labels this stream `citation chasing`.

**Citation index.** A pass over the scite index, closed on 2 August 2026,
surfaced 64 records through its queries and one more through citation chasing.
Fifteen were retained. The 50 exclusions were not recorded one by one, and the
queries, written in the native syntax of the index, were not kept.

**Re-screening and audit.** `data/screening_decisions.json` holds the decision
of 3 August 2026 on each of the 160 records, and those decisions have not been
changed. Its bibliographic fields follow `data/corpus.csv`, so a corrected
title or venue appears in both. The three records removed on 24 and 25 December 2026 keep
their rows there with the reason. `data/record_audit.csv` logs those removals and
the corrections made on those dates, each with the old value, the new value and
the evidence. Corrections made before those dates are in the version history of
the repository. Version 1.6.0 counted 114 studies. The audit found that one
record of the update pass duplicated a study already included, under a
shortened title and another journal, and that another appeared in a journal
that the scite index lists as predatory, which the peer-review criterion
excludes. Version 1.7.0 counted 113 because it still held the second. Versions 1.8.0 to
1.8.2 counted 112: a check of every Digital Object Identifier against the
scite index on 25 December 2026 found a database record in another journal on
that list, and it left under the same criterion.

Every included study carries a publication venue, and 105 of the 111 carry a
Digital Object Identifier. Four of the 111 are secondary studies (systematic
reviews, mapping studies, or surveys with a stated search), marked as such in
the `design` column of the corpus.

## Research questions

1. What mutation operators have been developed and used for testing the security of RESTful APIs?
2. What limitations or challenges are associated with current mutation operators?
3. What factors contribute to finding vulnerabilities in RESTful APIs?
4. What strategies are used to mitigate vulnerabilities in RESTful APIs?
5. What are the most common security misconfigurations encountered during the development of RESTful APIs?

## What is here

| Path | Contents |
|---|---|
| `data/corpus.csv` | The 111 included studies: authors, year, title, venue, DOI, question, provenance, and design (primary or secondary) |
| `data/primary-studies.bib` | The same studies as BibTeX, keyed `S1` to `S111` |
| `data/screening_decisions.json` | All 160 retrieved studies with the decision on each, the reason, and a verbatim fragment of the source behind every exclusion |
| `data/record_audit.csv` | The records removed and the fields corrected at the record audit of 24 December 2026: field, old value, new value, reason, evidence |
| `data/study_keys.csv` | The key `S<n>` of the bibliography against the `id` of each corpus row |
| `data/corpus_figures.json` | Every number the report quotes about the corpus: counts per question, stream, year, venue and document type, and the citation profile |
| `data/*.csv` | The aggregates behind each figure: per year, per venue, per document type, per question, per keyword, per author |
|  `queries/` | The search string for each question and each database |
| `figures/` | The bibliometric figures |
| `scripts/` | The queries as executed, the search runners, the script that recounts the corpus figures from the public files, and the scripts that derive the author tables, the evidence document and the corpus figures |
|  `docs/screening-evidence.md` | The excluded studies grouped by question, each with its evidence |

## Reproducing

The counts are checked first. From the root of the deposit, with the Python
standard library and no network:

```bash
python3 scripts/check_counts.py
```

The script recounts from `data/corpus.csv` every figure of
`data/corpus_figures.json` that needs no licensed field: studies, assignments,
research questions, streams, document types, venues, years, and the year
profile of each question. It then checks that the audit log, the screening
decisions, the study keys and the bibliography agree with the corpus, and it
exits with status 1 on the first disagreement. It names the figures it cannot
recount, which are the ones built on citation counts and on keywords.

The author tables and the evidence document derive from the files in `data/`,
so they rebuild without touching a database:

```bash
pip install pandas

python3 scripts/rebuild_author_aggregates.py   # author and co-authorship tables
python3 scripts/export_screening_evidence.py   # evidence document
```

`scripts/corpus_figures.py` is the one script that derived
`data/corpus_figures.json` and the per-year, per-venue, per-type, per-question
and per-keyword tables. It states what counts as a study, as an assignment, as
the age of a record and as a keyword. It reads the record-level corpus with the
citation and keyword fields, which this artifact does not redistribute, so it
runs once those fields are retrieved again:

```bash
python3 scripts/corpus_figures.py --corpus <records.csv> --audit data/record_audit.csv --out <dir>
```

The figures in `figures/` are drawn from those tables and are included as
images; the plotting code is not part of this artifact.

To run the searches themselves, see `queries/README.md`. Both APIs need a key of
your own, and the Web of Science Starter API allows fifty requests per day. The
counts of this review come from record exports of the two databases; the
runner repeats the queries through the APIs, and on Web of Science it filters
by year only.

## What this artifact does not redistribute

The corpus carries bibliographic facts: authors, title, year, venue, identifier,
document type, provenance, and this review's own screening decisions.

Abstracts, indexed keyword fields, affiliations and citation counts are the
indexing work of Scopus and Web of Science and are not redistributed here. The
search runner retrieves the bibliographic fields again under your own
credentials, with the citation count for Scopus only. Abstracts and keyword
fields come with a record export from each interface, which the runner does
not fetch.
Aggregates derived from those fields are included; the fields themselves are
not.

The exclusion evidence quotes a fragment of each excluded study's source record,
at most 260 characters and in most cases from its abstract, so that a screening
decision can be checked against the source it rests on. Some entries add the
record's keywords or the screener's note.

## Licence

Data under [CC BY 4.0](LICENSE-DATA). Code under [MIT](LICENSE-CODE).
