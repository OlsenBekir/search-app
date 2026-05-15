from datetime import datetime
from app.es_client import es
from app.config import ELASTICSEARCH_INDEX

def search_melding(query: str):
    resp = es.search(
        index=ELASTICSEARCH_INDEX,
        query={"match": {"melding": query}}
    )
    return _format_hits(resp)

def search_melding_highlight(query: str):
    resp = es.search(
        index=ELASTICSEARCH_INDEX,
        query={"match": {"melding": query}},
        highlight={
            "fields": {
                "melding": {}
            }
        }
    )
    results = []
    for hit in resp["hits"]["hits"]:
        results.append({
            "score": hit["_score"],
            "melding": hit["_source"]["melding"],
            "highlight": hit.get("highlight", {}).get("melding", []),
            "created_at": hit["_source"].get("created_at"),
        })
    return results

def search_melding_filter(query: str, start_date: str | None, end_date: str | None):
    must = [{"match": {"melding": query}}]
    filter_clauses = []

    if start_date or end_date:
        range_query = {}
        if start_date:
            range_query["gte"] = start_date
        if end_date:
            range_query["lte"] = end_date
        filter_clauses.append({"range": {"created_at": range_query}})

    body = {
        "query": {
            "bool": {
                "must": must,
                "filter": filter_clauses
            }
        }
    }

    resp = es.search(index=ELASTICSEARCH_INDEX, body=body)
    return _format_hits(resp)

def _format_hits(resp):
    results = []
    for hit in resp["hits"]["hits"]:
        results.append({
            "score": hit["_score"],
            "melding": hit["_source"]["melding"],
            "created_at": hit["_source"].get("created_at"),
        })
    return results
