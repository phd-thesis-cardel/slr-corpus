# Systematic review corpus: mutation testing for RESTful API security

Reproducibility artifact for a systematic literature review on mutation testing
applied to the security evaluation of RESTful APIs, over the publication window
2000 to December 2026.

It holds the corpus, the screening decision behind every study, the search
queries, the aggregate tables, and the code that derives them.

## Corpus

| | |
|---|---|
| Records identified by the first three streams | 254: 153 from the database queries, 36 from the update pass, 65 from a citation index |
| Entered the re-screening | 160: 109, 36 and 15 by stream |
| Excluded as outside scope at the re-screening | 46 |
| Removed at the record audit | 3: one duplicate, two in journals on a predatory-journal list |
| Retained from the first three streams | 111 |
| Screened in the closing pass | 112: 51 from the rerun search strings, 61 from an automated sweep |
| Retained from the closing pass | 19 |
| Included | **130** |
| Research-question assignments | 132 |

Per question: RQ1 25, RQ2 17, RQ3 60, RQ4 14, RQ5 16. Two studies answer two
questions each, which is why the assignments exceed the study count. By
provenance: 64 assignments from the database queries, 34 from the update pass,
15 from a citation index, 19 from the closing pass.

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
corpus when an audit of the review draft against the corpus found studies that
the synthesis cited and the corpus did not hold; all 36 were already cited in
the draft. An earlier automated search had
submitted the term blocks to the OpenAlex, Scopus and Web of Science interfaces
and screened the candidates with a language model. Its stored verdicts cover
1,099 candidates and 14 of the 36 are among them, eight proposed for inclusion
and six marked uncertain. The other 22 carry no stored verdict and no record of
how they were first found, so this stream cannot be reproduced from a query.
The runner of that search and its screening prompt are not part of this
artifact. The `provenance` column labels this stream `citation chasing`.

**Citation index.** A pass over the scite index
surfaced 64 records through its queries and one more through citation chasing.
Fifteen were retained. The 50 exclusions were not recorded one by one, and the
queries, written in the native syntax of the index, were not kept.

**Re-screening and audit.** `data/screening_decisions.json` holds the decision
of the re-screening on each of the 160 records of the first three streams, and
those decisions have not been changed. Their bibliographic fields follow
`data/corpus.csv`, so a corrected title or venue appears in both. The three
records removed at the record audit keep their rows there with the reason.
`data/record_audit.csv` logs those removals and the corrections made at the
audit, each with the old value, the new value and the evidence. Earlier
corrections are in the version history of the repository.

**Closing pass.** The closing pass extends the window to December 2026 and has
two parts. In the first, the registered search strings of the five questions
were run again in Scopus and Web of Science through their interfaces and
returned 242 records (197 and 45), 190 of them distinct. Of these, 139 were
already held (in the corpus, in the records of the earlier streams, or screened
in the second part). Of the new records from the rerun strings, 51 in all, 47
were excluded on title and abstract, 1 was excluded on its full text, which
reports no evaluation, and 3 were retained. Web of Science returned journal
articles only. The second part was an automated sweep that ran the same
strings against Scopus, Web of Science and OpenAlex, and seven queries against
the scite index, which left 2,795 records once those already in the corpus were
removed. Only the records whose title names mutation, object-level
authorization or API security were screened. Of the 61 candidates of the sweep,
3 were already in the corpus, 42 were excluded and 16 were retained. Two of the
16 are arXiv preprints admitted under the transparency exception, and two were
screened on the abstract of the publisher page. General mutation-testing studies
with no API or security aim were excluded under the criterion on unrelated
mutation domains. The references cited by the 19 retained studies were not
snowballed. A relevant record of the sweep whose title names none of the three
topics could be missed; for Scopus and Web of Science the first part covers that
case.

A language model proposed a decision for each new record from its title and
abstract. The author decided the inclusions and the doubtful records, and the
remaining records were excluded. The 112 records of the closing pass carry
`closing pass` as `provenance`, an `origin` field naming the search that
returned them, and the reason of each inclusion or exclusion. They carry no
fragment of the source record.

**Versions.** Version 1.6.0 counted 114 studies. The audit found that one
record of the update pass duplicated a study already included, under a
shortened title and another journal, and that another appeared in a journal
that the scite index lists as predatory, which the peer-review criterion
excludes. Version 1.7.0 counted 113 because it still held the second. Versions
1.8.0 to 1.8.2 counted 112: a later check of every Digital Object Identifier
against the scite index found a database record in another journal on that
list, and it left under the same criterion, which brought the count to 111.
Version 1.10.0 adds the closing pass. The keys `S<n>` follow the order of the
study list and differ from those of earlier versions.

Every included study carries a publication venue, and 124 of the 130 carry a
Digital Object Identifier. Four of the 130 are secondary studies (systematic
reviews, mapping studies, or surveys with a stated search), marked as such in
the `design` column of the corpus.

**Classification.** `data/classification.csv` has one row per study and six
fields: target, security focus, mutation level, technique, testing strategy and
validation context. Language models, each working alone, coded every study from
its title, keywords and abstract against a written codebook. Three coded the 111
studies held before the closing pass, and four coded the 19 studies of the
closing pass; the column `coders` records which. The majority value was kept.
On the closing pass a value was kept with three votes of four, or with two when
the other two coders differed from each other. The column `<field>_basis` says
how each value was reached. Across the 780 values, 620 are `unanimous`, 143 are
`majority`, 13 are `full text`, and 4 are `adjudicated`. The `full text` values
were checked against the full text of the study because no fragment of the
abstract supported them. The `adjudicated` values were two-against-two ties that
the author settled from the abstract. Of the 114 values of the closing pass, 98
were unanimous, 12 were decided by majority, and 4 were settled from the
abstract. No person repeated the coding. The row of a study with two research
questions carries the `id` of its first corpus row.

## Research questions

1. What mutation operators have been developed and used for testing the security of RESTful APIs?
2. What limitations or challenges are associated with current mutation operators?
3. What factors contribute to finding vulnerabilities in RESTful APIs?
4. What strategies are used to mitigate vulnerabilities in RESTful APIs?
5. What are the most common security misconfigurations encountered during the development of RESTful APIs?

## What is here

| Path | Contents |
|---|---|
| `data/corpus.csv` | The 130 included studies: authors, year, title, venue, DOI, question, provenance, and design (primary or secondary) |
| `data/primary-studies.bib` | The same studies as BibTeX, keyed `S1` to `S130` |
| `data/screening_decisions.json` | All 272 screened records with the decision on each and the reason; a verbatim fragment of the source behind each exclusion of the re-screening |
| `data/record_audit.csv` | The records removed and the fields corrected at the record audit: field, old value, new value, reason, evidence |
| `data/study_keys.csv` | The key `S<n>` of the bibliography against the `id` of each corpus row |
| `data/classification.csv` | The six classification fields of each of the 130 studies, with the basis of each value and the number of coders |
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
record's keywords or the screener's note. The records of the closing pass carry
the reason for the decision and no fragment.

## Licence

Data under [CC BY 4.0](LICENSE-DATA). Code under [MIT](LICENSE-CODE).
