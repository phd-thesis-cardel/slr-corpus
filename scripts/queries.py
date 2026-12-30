"""
Search queries for the 5 research questions, adapted per API, in two sets.

  database-queries  the strings behind the record exports of the review: the
                    first search in Scopus and Web of Science
  closing-pass      the strings run again when the review was closed; the
                    update pass used the same interface block

The sets differ in one block of RQ1, RQ2 and RQ3, the one that names the
interface. RQ4 and RQ5 are the same in both.

Each query is a dict with:
  - rq: research question identifier (RQ1..RQ5)
  - scopus: query string for Scopus TITLE-ABS-KEY syntax
  - wos: query string for Web of Science TS= syntax
"""

SERVICE_BLOCK = '("REST* API*" OR "Cloud* service*" OR "Web service*")'
SECURITY_BLOCK = '("RESTful API" OR "REST API" OR "API security")'
API_BLOCK = '("REST* API*" OR "Cloud* API*" OR "Web API*")'


def _queries(mutation_block: str, api_block: str) -> list[dict]:
    """The five queries, given the interface block of RQ1 and RQ2 and that of RQ3."""
    return [
        {
            "rq": "RQ1",
            "description": "What mutation operators have been developed and used for testing the security of RESTful APIs?",
            "scopus": (
                'TITLE-ABS-KEY("mutation testing" OR "mutation operator*" OR "software mutation*" '
                'OR "program mutation*" OR "mutation analysis") '
                'AND TITLE-ABS-KEY' + mutation_block + ' '
                'AND TITLE-ABS-KEY("security*" OR "vulnerabilit*" OR "privac*")'
            ),
            "wos": (
                'TS=("mutation testing" OR "mutation operator*" OR "software mutation*" '
                'OR "program mutation*" OR "mutation analysis") '
                'AND TS=' + mutation_block + ' '
                'AND TS=("security*" OR vulnerabilit* OR privac*)'
            ),
        },
        {
            "rq": "RQ2",
            "description": "What limitations or challenges are associated with current mutation operators?",
            "scopus": (
                'TITLE-ABS-KEY("mutation testing" OR "mutation operator*" OR "software mutation*" '
                'OR "program mutation*" OR "mutation analysis") '
                'AND TITLE-ABS-KEY' + mutation_block + ' '
                'AND TITLE-ABS-KEY(limitation* OR challenge* OR drawback* OR issue*)'
            ),
            "wos": (
                'TS=("mutation testing" OR "mutation operator*" OR "software mutation*" '
                'OR "program mutation*" OR "mutation analysis") '
                'AND TS=' + mutation_block + ' '
                'AND TS=(limitation* OR challenge* OR drawback* OR issue*)'
            ),
        },
        {
            "rq": "RQ3",
            "description": "What factors contribute to finding vulnerabilities in RESTful API services?",
            "scopus": (
                'TITLE-ABS-KEY' + api_block + ' '
                'AND TITLE-ABS-KEY("vulnerability" OR "security flaw" OR "exploit" OR "attack") '
                'AND TITLE-ABS-KEY("cause*" OR "factor*" OR "source*")'
            ),
            "wos": (
                'TS=' + api_block + ' '
                'AND TS=("vulnerability" OR "security flaw" OR "exploit" OR "attack") '
                'AND TS=("cause*" OR "factor*" OR "source*")'
            ),
        },
        {
            "rq": "RQ4",
            "description": "What strategies are used to mitigate vulnerabilities in RESTful APIs?",
            "scopus": (
                'TITLE-ABS-KEY("REST* API*" OR "Cloud* API*" OR "Web API*") '
                'AND TITLE-ABS-KEY(vulnerabilit* OR "security threat*" OR "attack*") '
                'AND TITLE-ABS-KEY("mitigation strateg*" OR "security framework*" OR "defense mechanis*" '
                'OR "vulnerability management" OR "risk reduction" OR "countermeasure*" '
                'OR "hardening technique*" OR "secure design")'
            ),
            "wos": (
                'TS=("REST* API*" OR "Cloud* API*" OR "Web API*") '
                'AND TS=(vulnerabilit* OR "security threat*" OR attack*) '
                'AND TS=("mitigation strateg*" OR "security framework*" OR "defense mechanis*" '
                'OR "vulnerability management" OR "risk reduction" OR "countermeasure*" '
                'OR "hardening technique*" OR "secure design")'
            ),
        },
        {
            "rq": "RQ5",
            "description": "What are the most common security misconfigurations encountered during the development of RESTful APIs?",
            "scopus": (
                'TITLE-ABS-KEY("RESTful API" OR "REST API") '
                'AND TITLE-ABS-KEY("securit* misconfiguration*" OR configuration*) '
                'AND TITLE-ABS-KEY(development* OR SDLC OR DevOps OR DevSecOps OR standar*)'
            ),
            "wos": (
                'TS=("RESTful API" OR "REST API") '
                'AND TS=("securit* misconfiguration*" OR configuration*) '
                'AND TS=(development* OR SDLC OR DevOps OR DevSecOps OR standar*)'
            ),
        },
    ]


QUERY_SETS = {
    "database-queries": _queries(SERVICE_BLOCK, SECURITY_BLOCK),
    "closing-pass": _queries(API_BLOCK, API_BLOCK),
}
