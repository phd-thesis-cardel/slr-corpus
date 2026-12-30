# Search queries

One file per research question per database, in two sets.

| Folder | What the strings are |
|---|---|
| `database-queries/` | The strings behind the record exports of the review, the first search in Scopus and Web of Science |
| `closing-pass/` | The strings run again when the review was closed. The update pass used the same interface block in these two databases |

The sets differ in one block of three questions, the one that names the
interface:

| Question | `database-queries` | `closing-pass` |
|---|---|---|
| RQ1, RQ2 | `"REST* API*" OR "Cloud* service*" OR "Web service*"` | `"REST* API*" OR "Cloud* API*" OR "Web API*"` |
| RQ3 | `"RESTful API" OR "REST API" OR "API security"` | `"REST* API*" OR "Cloud* API*" OR "Web API*"` |
| RQ4, RQ5 | the same in both sets | the same in both sets |

The closing-pass block is narrower for RQ1 and RQ2, because it drops the terms
for web and cloud services. Of the records that Scopus returned to the database
queries, it matches 1 of 18 for RQ1, 0 of 27 for RQ2 and 33 of 44 for RQ3. The
database exports do not store the query that produced them. The
`database-queries` strings are those kept in the version history of the review,
and all 121 records of the Scopus exports match them.

The automated sweep of the closing pass ran a broader form of the strings, and
the citation index was queried in its own syntax. Neither is in this folder.

| Question | Subject |
|---|---|
| RQ1 | Mutation operators developed for testing the security of RESTful APIs |
| RQ2 | Limitations and challenges of current mutation operators |
| RQ3 | Factors that contribute to finding vulnerabilities in RESTful APIs |
| RQ4 | Strategies used to mitigate vulnerabilities in RESTful APIs |
| RQ5 | Common security misconfigurations in RESTful API development |

```
<set>/rq<n>-scopus.txt   the string for Scopus
<set>/rq<n>-wos.txt      the string for Web of Science
queries.json             both sets, machine-readable
```

## Running them by hand

Paste the block into the `TITLE-ABS-KEY` field in Scopus or the `TS` field in
Web of Science. Line breaks in the files are for reading; the interface treats
the string as one line.

Set these two filters in the interface, since they are not part of the
strings:

- publication years 2000 to 2026 (the window closes in December 2026)
- document types article, conference paper, review, book chapter

Leave the language unfiltered. The review applied its language criterion at
screening, on each record's original-language field, and the Scopus exports of
the database queries carry the six records, five in Chinese and one in Spanish, that this
step removed. A language filter set at source drops them before they can be
counted.

## Running them through the APIs

`../scripts/probe_totals.py` reports how many records each query returns and how
many requests paginating it would cost. Run it first: the Web of Science Starter
API allows fifty requests per day and one per second, and a blind run can spend
the day's allowance on one question.

`../scripts/run_search.py` executes every query against both databases and
writes the retrieved records as JSON. It sets the year and document-type
filters on Scopus and the year filter only on Web of Science, and
`../scripts/probe_totals.py` sets the year filter only on both. Their counts
can therefore exceed those of a search with the two filters above set.

```bash
export SCOPUS_API_KEY=...      # https://dev.elsevier.com/
export WOS_API_KEY=...         # https://developer.clarivate.com/

python3 ../scripts/probe_totals.py --strings database-queries
python3 ../scripts/run_search.py --strings database-queries
```

`--strings closing-pass` runs the other set.

## Regenerating these files

The executable definitions are in `../scripts/queries.py`, and
`../scripts/export_queries.py` rebuilds this directory from them, so the text
files cannot drift from the strings that execute.
