#!/usr/bin/env python3
"""Recount the figures of the review from the public files of the deposit.

Run it from the root of the deposit, with no argument and no network:

    python3 scripts/check_counts.py

It reads data/corpus.csv and recomputes every figure of
data/corpus_figures.json that needs no licensed field: studies, assignments,
research questions, streams, document types, venues, years and the year
profile of each question. It then checks the audit log, the screening
decisions, the study keys and the bibliography against the corpus, and the
numbers README.md states against the recount.

Figures built on citation counts or on keywords are listed as not checkable:
Scopus and Web of Science license those fields and the deposit does not
redistribute them. scripts/corpus_figures.py derives them once the fields are
retrieved again.

Exit status 0 when every recount agrees, 1 otherwise. Standard library only.
"""
import collections, csv, json, re, statistics as st, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
try:
    from corpus_figures import quantile          # in the deposit
except ImportError:
    from cifras_corpus import quantile           # beside the master corpus

DEP = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent
DATA = DEP / "data"
STREAM = {"database": "Database queries", "citation chasing": "Citation chasing",
          "citation index": "Citation index", "closing pass": "Closing pass"}
PROFILE_KEY = {"database": "database", "citation chasing": "update",
               "citation index": "citation_index", "closing pass": "closing_pass"}
FIELD = {"Title": "title", "Authors": "authors", "Year": "year",
         "Source title": "venue", "Document Type": "doc_type", "DOI": "doi"}
NOT_CHECKABLE = ["profile.*.citations_mean", "profile.*.citations_median",
                 "profile.*.citations_max", "profile.*.per_year_mean",
                 "profile.*.per_year_median", "profile.*.uncited",
                 "uncited_assignments", "citation_index_stream.uncited", "keywords"]


def rows_of(name):
    with (DATA / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def study_key(r):
    return r["doi"].strip().lower() or re.sub(r"[^a-z0-9]+", " ", r["title"].lower()).strip()


def main():
    corpus = rows_of("corpus.csv")
    quoted = json.loads((DATA / "corpus_figures.json").read_text(encoding="utf-8"))
    bad, done = [], 0

    def same(name, recount, stated):
        nonlocal done
        done += 1
        if recount == stated:
            return
        if isinstance(recount, list) and isinstance(stated, list) and len(recount) + len(stated) > 12:
            a, b = set(map(str, recount)), set(map(str, stated))    # a long list: show only what differs
            recount, stated = sorted(a - b), sorted(b - a)
            name += " (difference only)"
        bad.append(f"{name}: recount {recount!r}, stated {stated!r}")

    # --- figures of the corpus
    n = len(corpus)
    studies = collections.defaultdict(list)
    for r in corpus:
        studies[study_key(r)].append(r)
    same("assignments", n, quoted["assignments"])
    same("studies", len(studies), quoted["studies"])
    same("studies_in_two_questions", sum(1 for v in studies.values() if len(v) > 1),
         quoted["studies_in_two_questions"])
    same("assignments_with_doi", sum(1 for r in corpus if r["doi"].strip()), quoted["assignments_with_doi"])
    same("studies_with_doi", sum(1 for v in studies.values() if v[0]["doi"].strip()), quoted["studies_with_doi"])
    by_rq = collections.Counter(r["rq"].split(":")[0] for r in corpus)
    same("by_question", dict(sorted(by_rq.items())), quoted["by_question"])
    by_stream = collections.Counter(STREAM[r["provenance"]] for r in corpus)
    same("by_stream", dict(by_stream), {k: v for k, v in quoted["by_stream"].items()})
    by_type = collections.Counter(r["doc_type"] for r in corpus)
    same("document_types", {k: {"n": v, "percent": round(100 * v / n)} for k, v in by_type.items()},
         quoted["document_types"])
    by_venue = collections.Counter(r["venue"] for r in corpus)
    mult = collections.Counter(by_venue.values())
    same("venues.distinct", len(by_venue), quoted["venues"]["distinct"])
    same("venues.top", [list(kv) for kv in sorted(by_venue.items(), key=lambda kv: (-kv[1], kv[0]))[:5]],
         quoted["venues"]["top"])
    same("venues.with_k_records", {str(k): v for k, v in mult.items()}, quoted["venues"]["with_k_records"])
    years = [int(r["year"]) for r in corpus]
    same("years", {"min": min(years), "max": max(years),
                   "per_year": {str(k): v for k, v in sorted(collections.Counter(years).items())}},
         quoted["years"])
    ref = quoted["ref_year"]
    ci = [r for r in corpus if r["provenance"] == "citation index"]
    same("citation_index_stream.n", len(ci), quoted["citation_index_stream"]["n"])
    same("citation_index_stream.of_ref_year", sum(1 for r in ci if int(r["year"]) == ref),
         quoted["citation_index_stream"]["of_ref_year"])
    for q, stated in quoted["profile"].items():
        sub = [r for r in corpus if q == "All" or r["rq"].split(":")[0] == q.split(":")[0]]
        ys = [int(r["year"]) for r in sub]
        src = collections.Counter(PROFILE_KEY[r["provenance"]] for r in sub)
        recount = {"n": len(sub), "database": src["database"], "update": src["update"],
                   "citation_index": src["citation_index"], "closing_pass": src["closing_pass"],
                   "year_median": st.median(ys),
                   "year_q1": quantile(ys, 0.25), "year_q3": quantile(ys, 0.75),
                   "year_min": min(ys), "year_max": max(ys), "from_2021": sum(1 for y in ys if y >= 2021)}
        same(f"profile.{q}", recount, {k: stated[k] for k in recount})

    # --- audit log against the corpus
    by_id = {r["id"]: r for r in corpus}
    audit = rows_of("record_audit.csv")
    removed = [a for a in audit if a["action"] == "remove"]
    same("removed records absent from the corpus", [a["record_id"] for a in removed if a["record_id"] in by_id], [])
    last = {}
    for a in audit:                                   # the last correction of a field is the one that holds
        if a["action"] == "set_field" and a["record_id"] in by_id:
            last[(a["record_id"], a["field"])] = a["new_value"]
    same("corrected fields hold their new value",
         [k for k, v in last.items() if by_id[k[0]][FIELD[k[1]]].strip() != v.strip()], [])

    # --- screening decisions
    dec = json.loads((DATA / "screening_decisions.json").read_text(encoding="utf-8"))
    kinds = collections.Counter(d["decision"] for d in dec)
    same("screening: included records are the studies", kinds["included"], len(studies))
    same("screening: records removed at the audit", kinds["removed at record audit"], len(removed))
    same("screening: every record has a decision", sum(kinds.values()), len(dec))
    same("screening: corpus rows named by the included records",
         sorted(i for d in dec if d["decision"] == "included" for i in map(str, d["corpus_ids"])),
         sorted(by_id))

    # --- keys and bibliography
    keys = rows_of("study_keys.csv")
    same("keys: one row per assignment", sorted(k["corpus_id"] for k in keys), sorted(by_id))
    same("keys: one key per study", len({k["key"] for k in keys}), len(studies))
    bib = set(re.findall(r"^@\w+\{([^,]+),", (DATA / "primary-studies.bib").read_text(encoding="utf-8"), re.M))
    same("bibliography: its entries are the study keys", sorted(bib), sorted({k["key"] for k in keys}))

    # --- closing pass, from the screening decisions
    closing = [d for d in dec if d["provenance"] == "closing pass"]
    rerun = collections.Counter(d["decision"] for d in closing if d["origin"].startswith("rerun"))
    sweep = collections.Counter(d["decision"] for d in closing if d["origin"].startswith("automated"))
    fulltext = sum(1 for d in closing if d["decision"] == "excluded"
                   and d["exclusion_reason"].startswith("Full text"))
    late_rows = [d for d in closing if "no earlier decision" in d["origin"]]
    undecided = collections.Counter(d["decision"] for d in late_rows)
    twice = {str(i) for d in late_rows if d["decision"] == "included" for i in d["corpus_ids"]}
    same("closing pass: included records are the stream",
         sorted(str(i) for d in closing if d["decision"] == "included" for i in d["corpus_ids"]),
         sorted(r["id"] for r in corpus if r["provenance"] == "closing pass"))
    same("closing pass: every record has a reason",
         [d["title"] for d in closing
          if d["decision"] != "already in the corpus"
          and not (d["exclusion_reason"] or d.get("inclusion_reason"))], [])
    same("closing pass: no source text", [d["title"] for d in closing if d["exclusion_evidence"]], [])

    # --- classification
    FIELDS = ["target", "focus", "mutation_level", "technique", "strategy", "validation"]
    cls = rows_of("classification.csv")
    key_of = {k["corpus_id"]: k["key"] for k in keys}
    same("classification: one row per study", sorted(c["key"] for c in cls), sorted({k["key"] for k in keys}))
    same("classification: the key of each row is the key of its corpus row",
         [c["key"] for c in cls if key_of.get(c["corpus_id"]) != c["key"]], [])
    same("classification: every value has a basis",
         [c["key"] for c in cls for f in FIELDS
          if not c[f] or c[f + "_basis"] not in ("unanimous", "majority", "full text", "adjudicated")], [])
    same("classification: three coders before the closing pass, four or two on it",
         [c["key"] for c in cls
          if c["coders"] != ("2" if c["corpus_id"] in twice
                             else "4" if by_id[c["corpus_id"]]["provenance"] == "closing pass" else "3")], [])
    basis = collections.Counter(c[f + "_basis"] for c in cls for f in FIELDS)
    late = collections.Counter(c[f + "_basis"] for c in cls if c["coders"] == "4" for f in FIELDS)
    pair = collections.Counter(c[f + "_basis"] for c in cls if c["coders"] == "2" for f in FIELDS)

    # --- the numbers README.md states
    readme = DEP / "README.md"
    if readme.exists():
        text = " ".join(readme.read_text(encoding="utf-8").split())

        def stated(name, pattern, recount):
            m = re.search(pattern, text)
            same(f"README: {name}", recount, [int(g) for g in m.groups()] if m else "sentence not found")

        rq = [by_rq[f"RQ{i}"] for i in range(1, 6)]
        stated("included studies", r"\| Included \| \*\*(\d+)\*\* \|", [len(studies)])
        stated("assignments", r"\| Research-question assignments \| (\d+) \|", [n])
        stated("records removed at the audit", r"\| Removed at the record audit[^|]*\| (\d+)", [len(removed)])
        stated("per question", r"RQ1 (\d+), RQ2 (\d+), RQ3 (\d+), RQ4 (\d+), RQ5 (\d+)", rq)
        stated("per stream", r"(\d+) assignments from the database queries, (\d+) from the update pass, (\d+) from a citation index\D{0,40}?(\d+) from (?:a|the) closing pass",
               [by_stream["Database queries"], by_stream["Citation chasing"], by_stream["Citation index"], by_stream["Closing pass"]])
        stated("studies with a DOI", r"(\d+) of the (\d+) carry a Digital Object Identifier",
               [sum(1 for v in studies.values() if v[0]["doi"].strip()), len(studies)])
        stated("rows of the corpus file", r"The (\d+) included studies", [len(studies)])
        stated("last bibliography key", r"keyed `S1` to `S(\d+)`", [len(studies)])
        stated("screening records", r"All (\d+) screened records", [len(dec)])
        stated("rerun strings", r"(\d+) were screened: (\d+) new records and (\d+) that",
               [sum(rerun.values()), sum(rerun.values()) - sum(undecided.values()), sum(undecided.values())])
        stated("decisions on the rerun strings", r"Of the (\d+), (\d+) were excluded on title and abstract, (\d+) was excluded on its full text\D+(\d+) were retained: (\d+) of the new records and (\d+) of",
               [sum(rerun.values()), rerun["excluded"] - fulltext, fulltext, rerun["included"],
                rerun["included"] - undecided["included"], undecided["included"]])
        stated("automated sweep", r"Of the (\d+) candidates of the sweep, (\d+) were already in the corpus, (\d+) were excluded and (\d+) were retained",
               [sum(sweep.values()), sweep["already in the corpus"], sweep["excluded"], sweep["included"]])
        stated("classification values", r"Across the (\d+) values", [len(cls) * len(FIELDS)])
        stated("classification values by basis",
               r"(\d+) are `unanimous`, (\d+) are `majority`, (\d+) are `full text`, and (\d+) are `adjudicated`",
               [basis["unanimous"], basis["majority"], basis["full text"], basis["adjudicated"]])
        stated("classification by four coders",
               r"Of the (\d+) values read by four coders, (\d+) were unanimous, (\d+) were decided by majority, and (\d+)",
               [sum(late.values()), late["unanimous"], late["majority"], late["adjudicated"]])
        stated("classification by two coders",
               r"the two readings agree on (\d+) of the (\d+) values\D+(\d+) differences",
               [pair["unanimous"], sum(pair.values()), pair["adjudicated"]])

    for line in bad:
        print("MISMATCH", line)
    print(f"{done - len(bad)} of {done} recounts agree with data/corpus_figures.json and the audit trail "
          f"({len(studies)} studies, {n} assignments)")
    print("not checkable from this deposit (licensed citation and keyword fields): " + ", ".join(NOT_CHECKABLE))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
