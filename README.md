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
| Screened in the closing pass | 159: 98 from the rerun search strings, 61 from an automated sweep |
| Retained from the closing pass | 31 |
| Included | **142** |
| Research-question assignments | 144 |

Per question: RQ1 25, RQ2 17, RQ3 65, RQ4 18, RQ5 19. Two studies answer two
questions each, which is why the assignments exceed the study count. By
provenance: 64 assignments from the database queries, 34 from the update pass,
15 from a citation index, 31 from the closing pass.

## Search and selection, stream by stream

**Search strings.** `queries/` holds two sets of strings. The set
`database-queries` is the one behind the record exports of the first stream.
The set `closing-pass` was run again when the review was closed, and its
interface block is also the one the update pass used in Scopus and Web of
Science. The two sets differ in RQ1, RQ2 and RQ3, and only in the block that
names the interface. For RQ1 and RQ2 the closing-pass block is narrower,
because it drops the terms for web and cloud services. Of the records that
Scopus returned to the database queries, it matches 1 of 18 for RQ1, 0 of 27
for RQ2 and 33 of 44 for RQ3.

**Database queries.** Scopus returned 121 records (18, 27, 44, 3 and 29 for RQ1
to RQ5) and Web of Science 32 (7, 8, 9, 3 and 5), 153 in all. Removing 29
duplicates left 124: 23 came from both databases, four were returned for two
questions, and two are repeated rows of one grant record. Five studies, six
records before duplicate removal, were removed on language. Eight more were
removed at screening and the reason for each was not logged. Two records
returned only by Web of Science entered through the update pass and are counted
there. That leaves 109. The database exports are not redistributed, so a new
run of the queries can be compared with these counts, but the removals cannot
be replayed record by record from this artifact. The Scopus export of RQ4
holds three records, published in 2013 and 2014; the closing pass, which ran
the same string for that question, covered the rest of the window in Scopus.
The database exports of RQ1 and RQ2 end in 2024. The Web of Science export of
RQ1 comes from an all-databases search, and three of its seven rows repeat one
grant record; those of RQ2 to RQ5 come from the Core Collection.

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
two parts. In the first, the `closing-pass` strings of the five questions were
run in Scopus and Web of Science through their interfaces and returned 242
records (197 and 45), 190 of them distinct. Of these, 92 were in the corpus or
in the records of an earlier stage, and 98 were screened: 51 new records and 47
that a test rerun of the strings had returned before and that had no decision
on record. Of the 98, 82 were excluded on title and abstract, 1 was excluded on
its full text, which reports no evaluation, and 15 were retained: 3 of the new
records and 12 of the 47. Ten of those 12 were doubtful in the proposal of the
model and entered by decision of the author; `inclusion_reason` says so in each
one. Two of the ten report no measurement in the abstract, so screening did not
confirm their empirical evidence. Web of Science returned journal articles only.

The second part was an automated sweep of recent publications, limited to those
dated 2026 or later in Scopus and Web of Science and to the last months of the
window in OpenAlex. In the two databases it ran a broader form of the strings,
whose interface block also names web services, microservices and OpenAPI;
OpenAlex received the term blocks of the update pass. That broader form is not
in `queries/`. The three sources left 2,795 records once those already in the
corpus were removed, and seven queries against the scite index completed the
sweep. Only the records whose title names mutation, object-level authorization
or API security were screened. Of the 61 candidates of the sweep, 3 were
already in the corpus, 42 were excluded and 16 were retained. Two of the 16 are
arXiv preprints admitted under the transparency exception, and two were
screened on the abstract of the publisher page. General mutation-testing studies
with no API or security aim were excluded under the criterion on unrelated
mutation domains. The references cited by the 31 retained studies were not
snowballed.

**What the closing pass can miss.** A relevant record of the sweep whose title
names none of the three topics could be missed. For Scopus and Web of Science
the first part covers that case, except for the terms for web and cloud
services, which its strings do not include for RQ1 and RQ2. The sweep did search
web services in the two databases, but only among publications dated 2026 or
later. A study on web service mutation indexed after the database queries could
therefore be missing if it does not name a REST, cloud or web API. The studies
of RQ1 and RQ2 dated 2025 and 2026 reached the corpus through the update pass,
the citation index and OpenAlex.

A language model proposed a decision for each new record from its title and
abstract. The author decided the inclusions and the doubtful records, and the
remaining records were excluded. The 159 records of the closing pass carry
`closing pass` as `provenance`, an `origin` field naming the search that
returned them, and the reason of each inclusion or exclusion. The `origin` of
the 47 records described above ends in `(no earlier decision)`. None of the 159
carries a fragment of the source record.

**Versions.** Version 1.6.0 counted 114 studies. The audit found that one record
of the update pass duplicated a study already included, under a shortened title
and another journal, and that another appeared in a journal that the scite index
lists as predatory, which the peer-review criterion excludes. Version 1.7.0
counted 113 because it still held the second. Versions 1.8.0 to 1.8.2 counted
112: a later check of every Digital Object Identifier against the scite index
found a database record in another journal on that list, and it left under the
same criterion, which brought the count to 111. Version 1.10.0 added the closing
pass and counted 130. Version 1.11.0 adds 12 studies from the 47 records without
a decision, which 1.10.0 counted as already held, and the strings of the
database queries. Up to 1.10.0 `queries/` held only the closing-pass strings and
presented them as those of the whole search. The keys `S<n>` follow the order of
the study list and differ from those of earlier versions.

Every included study carries a publication venue, and 136 of the 142 carry a
Digital Object Identifier. Four of the 142 are secondary studies (systematic
reviews, mapping studies, or surveys with a stated search), marked as such in
the `design` column of the corpus.

**Classification.** `data/classification.csv` has one row per study and six
fields: target, security focus, mutation level, technique, testing strategy and
validation context. Language models, each working alone, coded every study from
its title, keywords and abstract against a written codebook. The column `coders`
records how many read each study: three for the 111 studies held before the
closing pass, four for 19 studies of the closing pass, and two for the 12 that
came from the 47 records without a decision. The majority value was kept. With
four coders a value was kept with three votes, or with two when the other two
coders differed from each other. The column `<field>_basis` says how each value
was reached. Across the 852 values, 688 are `unanimous`, 143 are `majority`, 13
are `full text`, and 8 are `adjudicated`. The `full text` values were checked
against the full text of the study because no fragment of the abstract supported
them. The `adjudicated` values had no majority and were settled from the
abstract. Of the 114 values read by four coders, 98 were unanimous, 12 were
decided by majority, and 4 were two-against-two ties that the author settled. On
the 12 studies read twice, the two readings agree on 68 of the 72 values, and
the 4 differences were settled by the model of the first reading; the author
then checked the four values against the abstracts and kept them. Both readings
come from one family of models, so their agreement is weaker evidence than that
of the four coders. No person repeated the coding. The row of a study with two
research questions carries the `id` of its first corpus row.

## Research questions

1. What mutation operators have been developed and used for testing the security of RESTful APIs?
2. What limitations or challenges are associated with current mutation operators?
3. What factors contribute to finding vulnerabilities in RESTful APIs?
4. What strategies are used to mitigate vulnerabilities in RESTful APIs?
5. What are the most common security misconfigurations encountered during the development of RESTful APIs?

## What is here

| Path | Contents |
|---|---|
| `data/corpus.csv` | The 142 included studies: authors, year, title, venue, DOI, question, provenance, and design (primary or secondary) |
| `data/primary-studies.bib` | The same studies as BibTeX, keyed `S1` to `S142` |
| `data/screening_decisions.json` | All 319 screened records with the decision on each and the reason; a verbatim fragment of the source behind each exclusion of the re-screening |
| `data/record_audit.csv` | The records removed and the fields corrected at the record audit: field, old value, new value, reason, evidence |
| `data/study_keys.csv` | The key `S<n>` of the bibliography against the `id` of each corpus row |
| `data/classification.csv` | The six classification fields of each of the 142 studies, with the basis of each value and the number of coders |
| `data/corpus_figures.json` | Every number the report quotes about the corpus: counts per question, stream, year, venue and document type, and the citation profile |
| `data/*.csv` | The aggregates behind each figure: per year, per venue, per document type, per question, per keyword, per author |
| `queries/` | The search strings for each question and each database, in two sets: those of the database queries and those of the closing pass |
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
