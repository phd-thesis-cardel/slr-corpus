#!/usr/bin/env python3
"""Every figure the review reports, derived from the master corpus.

Reads the record-level corpus and never writes to it. Writes the aggregates
the figure scripts consume and a JSON file that holds each number quoted in
the thesis and in the review article.

    python3 <this script>            # regenerate the aggregates and the JSON file
    python3 <this script> --check    # fail if the files on disk differ from the corpus

Definitions:
  assignment  one row of the corpus (a study counted once per research question)
  study       rows that share a DOI, or a normalized title when there is no DOI
  age         REF_YEAR - year + 1, so a record of REF_YEAR has age 1
  keyword     author and index keywords of a row, lower-cased, counted once per row

The script needs the record-level corpus, with the citation and keyword fields
that Scopus and Web of Science license. A copy of this script travels in the
public deposit of the review, which does not redistribute those fields; there
it documents the definitions and runs once the fields are retrieved again:

    python3 <this script> --corpus <records.csv> --audit <audit.csv> --out <dir>

Standard library only.
"""
import collections, csv, io, itertools, json, re, statistics as st, sys
from pathlib import Path

def _opt(flag, default):
    return Path(sys.argv[sys.argv.index(flag) + 1]).resolve() if flag in sys.argv else default


HERE = Path(__file__).resolve().parent
OUT = _opt("--out", HERE / "biblio_output")
MASTER = _opt("--corpus", HERE / "biblio_output" / "corpus_unificado.csv")
AUDIT = _opt("--audit", HERE / "auditoria_registros.csv")
REF_YEAR = 2026
STREAM = {"Scopus": "Database queries", "slr-update": "Citation chasing", "Search update 2026-08": "Citation index",
          "Search update 2026-12": "Closing pass"}
NOT_KEYWORDS = {"stateofart", "nan"}          # BibTeX tags and empty cells, not keywords


def load():
    with MASTER.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    fields = list(rows[0].keys())
    return rows, fields


def study_key(r):
    return r["DOI"].strip().lower() or re.sub(r"[^a-z0-9]+", " ", r["Title"].lower()).strip()


def keywords(r):
    ks = {k.strip().lower() for f in ("Author Keywords", "Index Keywords") for k in r[f].split(";")}
    return ks - NOT_KEYWORDS - {""}


def quantile(v, p):
    v = sorted(v); k = (len(v) - 1) * p; f = int(k); c = min(f + 1, len(v) - 1)
    return v[f] + (v[c] - v[f]) * (k - f)


def as_csv(header, rows):
    buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n"); w.writerow(header); w.writerows(rows)
    return buf.getvalue()


def check_audit(rows):
    """The corpus must agree with the audit log: removed records stay out."""
    if not AUDIT.exists():
        return
    ids = {r["Article_ID"] for r in rows}
    with AUDIT.open(newline="", encoding="utf-8") as fh:
        for a in csv.DictReader(fh):
            rid = a.get("article_id") or a.get("record_id")
            if a["action"] == "remove" and rid in ids:
                sys.exit(f"record {rid} was removed on {a['date']} ({a['reason']}) and is back in the corpus")
    for r in rows:
        if "stateofart" in (r["Author Keywords"] + r["Index Keywords"]).lower():
            sys.exit(f"record {r['Article_ID']} carries the BibTeX tag 'stateofart' as a keyword")


def build(rows, fields):
    files = {}
    cites = [float(r["Cited by"] or 0) for r in rows]
    years = [int(r["Year"]) for r in rows]
    age = [REF_YEAR - y + 1 for y in years]
    cpy = [c / a for c, a in zip(cites, age)]
    rqs = sorted({r["RQ"] for r in rows})

    # --- production
    by_year = collections.Counter(years)
    files["pubs_por_anio.csv"] = as_csv(["Year", "N_articulos"], sorted(by_year.items()))
    by_type = collections.Counter(r["Document Type"] for r in rows)
    files["pubs_por_tipo_documento.csv"] = as_csv(["Document Type", "N_articulos"], sorted(by_type.items(), key=lambda kv: (-kv[1], kv[0])))
    by_venue = collections.Counter(r["Source title"] for r in rows)
    files["pubs_por_fuente.csv"] = as_csv(["Source title", "N_articulos"], sorted(by_venue.items(), key=lambda kv: (-kv[1], kv[0])))
    by_rq = collections.Counter(r["RQ"] for r in rows)
    files["articulos_por_RQ.csv"] = as_csv(["RQ", "N_articulos"], [(q, by_rq[q]) for q in rqs])

    # --- citations
    prof, rq_rows = {}, []
    for key in rqs + ["All"]:
        idx = [i for i, r in enumerate(rows) if key == "All" or r["RQ"] == key]
        c = [cites[i] for i in idx]; y = [years[i] for i in idx]; p = [cpy[i] for i in idx]
        src = collections.Counter(STREAM[rows[i]["Source"]] for i in idx)
        prof[key.split(":")[0]] = {
            "n": len(idx), "database": src["Database queries"], "update": src["Citation chasing"], "citation_index": src["Citation index"], "closing_pass": src["Closing pass"],
            "year_median": st.median(y), "year_q1": quantile(y, .25), "year_q3": quantile(y, .75), "year_min": min(y), "year_max": max(y),
            "from_2021": sum(1 for v in y if v >= 2021),
            "citations_mean": round(st.mean(c), 1), "citations_median": st.median(c), "citations_max": int(max(c)),
            "per_year_mean": round(st.mean(p), 2), "per_year_median": round(st.median(p), 2), "uncited": sum(1 for v in c if v == 0)}
        if key != "All":
            rq_rows.append((key, len(idx), st.mean(c), st.median(c), int(max(c))))
    files["citas_por_RQ.csv"] = as_csv(["RQ", "count", "mean", "median", "max"], rq_rows)
    desc = [("count", float(len(cites))), ("mean", st.mean(cites)), ("std", st.stdev(cites)), ("min", min(cites)),
            ("25%", quantile(cites, .25)), ("50%", st.median(cites)), ("75%", quantile(cites, .75)), ("max", max(cites))]
    files["impacto_citas_descriptivos.csv"] = as_csv(["stat", "Cited by"], desc)
    order = sorted(range(len(rows)), key=lambda i: (-cites[i], int(rows[i]["Article_ID"])))
    files["top20_articulos_mas_citados.csv"] = as_csv(fields, [[rows[i][f] for f in fields] for i in order[:20]])
    files["corpus_con_citas_normalizadas.csv"] = as_csv(fields + ["Age", "Citations_per_year"],
        [[r[f] for f in fields] + [a, round(p, 4)] for r, a, p in zip(rows, age, cpy)])

    # --- keywords
    kw_rows = [(r["Article_ID"], k) for r in rows for k in sorted(keywords(r))]
    files["keywords_long.csv"] = as_csv(["Article_ID", "Keyword"], kw_rows)
    kw_freq = collections.Counter(k for _, k in kw_rows)
    files["keywords_frecuencia.csv"] = as_csv(["Keyword", "N_articulos"], sorted(kw_freq.items(), key=lambda kv: (-kv[1], kv[0])))
    edges = collections.Counter()
    for r in rows:
        for a, b in itertools.combinations(sorted(keywords(r)), 2):
            edges[(a, b)] += 1
    files["keywords_coocurrencia_edge_list.csv"] = as_csv(["Keyword1", "Keyword2", "Weight"], [(a, b, w) for (a, b), w in sorted(edges.items())])

    # --- streams per research question (consumed by the provenance figure)
    cols = ["Database queries", "Citation chasing", "Citation index", "Closing pass"]
    tab = [[q] + [sum(1 for r in rows if r["RQ"] == q and STREAM[r["Source"]] == c) for c in cols] + [by_rq[q]] for q in rqs]
    tab.append(["TOTAL"] + [sum(t[i] for t in tab) for i in (1, 2, 3, 4)] + [len(rows)])
    files["../consolidated/systematic_review_summary_stats.csv"] = as_csv(["Research Question"] + cols + ["Total Articles"], tab)

    # --- the numbers quoted in the documents
    studies = collections.defaultdict(list)
    for r in rows:
        studies[study_key(r)].append(r)
    mult = collections.Counter(by_venue.values())
    n = len(rows)
    cifras = {
        "_source": "record-level corpus, one row per RQ-assignment, with citation and keyword fields", "ref_year": REF_YEAR,
        "assignments": n, "studies": len(studies),
        "studies_in_two_questions": sum(1 for v in studies.values() if len(v) > 1),
        "assignments_with_doi": sum(1 for r in rows if r["DOI"].strip()),
        "studies_with_doi": sum(1 for v in studies.values() if v[0]["DOI"].strip()),
        "by_question": {q.split(":")[0]: by_rq[q] for q in rqs},
        "by_stream": {c: sum(1 for r in rows if STREAM[r["Source"]] == c) for c in cols},
        "profile": prof,
        "document_types": {k: {"n": v, "percent": round(100 * v / n)} for k, v in sorted(by_type.items(), key=lambda kv: -kv[1])},
        "venues": {"distinct": len(by_venue), "top": sorted(by_venue.items(), key=lambda kv: (-kv[1], kv[0]))[:5],
                   "with_k_records": {str(k): v for k, v in sorted(mult.items(), reverse=True)}},
        "years": {"min": min(years), "max": max(years), "per_year": {str(k): v for k, v in sorted(by_year.items())}},
        "uncited_assignments": sum(1 for c in cites if c == 0),
        "citation_index_stream": {"n": sum(1 for r in rows if STREAM[r["Source"]] == "Citation index"),
                                  "of_ref_year": sum(1 for r in rows if STREAM[r["Source"]] == "Citation index" and int(r["Year"]) == REF_YEAR),
                                  "uncited": sum(1 for r, c in zip(rows, cites) if STREAM[r["Source"]] == "Citation index" and c == 0)},
        "keywords": {"assignments_with_keywords": sum(1 for r in rows if keywords(r)), "distinct": len(kw_freq),
                     "top20": sorted(kw_freq.items(), key=lambda kv: (-kv[1], kv[0]))[:20]},
    }
    files["cifras_corpus.json"] = json.dumps(cifras, indent=1, ensure_ascii=False) + "\n"
    return files, cifras


def main():
    rows, fields = load()
    check_audit(rows)
    files, cifras = build(rows, fields)
    if "--check" in sys.argv:
        stale = [n for n, body in files.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != body]
        if stale:
            sys.exit("stale, run cifras_corpus.py: " + ", ".join(stale))
        print(f"ok: {len(files)} files agree with the corpus ({cifras['studies']} studies, {cifras['assignments']} assignments)")
        return
    for name, body in files.items():
        (OUT / name).resolve().write_text(body, encoding="utf-8")
    print(f"{cifras['studies']} studies, {cifras['assignments']} assignments; {len(files)} files written under {OUT}")


if __name__ == "__main__":
    main()
