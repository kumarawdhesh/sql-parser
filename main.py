# ============================================================
#                LINEAGE ENGINE (SQL + MONGO)
# ============================================================
import json
import sqlglot
from sqlglot import exp
from typing import Any, Dict, List, Optional, Set
from test_sql import parse_metadata_and_extract_lineage

from koushik.test_sql_dec_24_k import parse_metadata_and_extract_lineage as kmf
import base64
import re
# from test_sql_my import parse_metadata_and_extract_lineage as MY
# from parse_sql_from_copilot import parse_metadata_and_extract_lineage
# from test_deep_rec_lineage import parse_metadata_and_extract_lineage




SPARK_MAP_REGEX = re.compile(
    r"\b(map|create_map)\s*\(",
    re.IGNORECASE
)


def is_spark_map_sql(sql: str) -> bool:
    """
    Identify whether given SQL string is Spark MAP SQL.
    
    Returns:
        True  -> Spark MAP SQL
        False -> Normal SQL
    """

    if not sql or not sql.strip():
        return False

    if not SPARK_MAP_REGEX.search(sql):
        return False
    return True

def _generate_lineage_sql(sql: str, regulation: str, metadatakey: str,
                           view_name: str, dialect: Optional[str]) -> List[Dict[str, str]]:
        if is_spark_map_sql(sql):
            res = [{
                "Database Name": "",
                "Table Name": "",
                "Column Name": "",
                "Alias Name": "",
                "Regulation": regulation,
                "Metadatakey": metadatakey,
                "View Name": view_name,
                "Remarks": "Spark complex SQL -MAP function"
            }]
            return  res
        else:
            metadata = {"sql_query": base64.b64encode(sql.encode()).decode()}
            rows = parse_metadata_and_extract_lineage(json.dumps(metadata), regulation, metadatakey, view_name)
            return rows
        


# ============================================================
#                UNIFIED PUBLIC FUNCTION
# ============================================================

def parse_sql_lineage(
    source: Any,
    regulation: Optional[str] = None,
    metadatakey: Optional[str] = None,
    view_name: Optional[str] = None,
    dialect: Optional[str] = None
) -> List[Dict[str, str]]:

    source_str = source.strip()
    if isinstance(source, str) and (source_str.startswith("{") and source_str.endswith("}")):
        res = [{
            "Database Name": "",
            "Table Name": "",
            "Column Name": "",
            "Alias Name": "",
            "Regulation": regulation,
            "Metadatakey": metadatakey,
            "View Name": view_name,
            "Remarks": "ignored_elastic_query"
        }]
        return res
        
    elif isinstance(source, str) and  (source_str.startswith("[") and source_str.endswith("]")):
        res = [{
                "Database Name": "",
                "Table Name": "",
                "Column Name": "",
                "Alias Name": "",
                "Regulation": regulation,
                "Metadatakey": metadatakey,
                "View Name": view_name,
                "Remarks": "ignored_mongo_query"
            }]
        return res
    # SQL branch
    elif isinstance(source, str):
        return _generate_lineage_sql(source, regulation, metadatakey, view_name, dialect)

    return []

if __name__ == "__main__":
#     mongo_query = """[{
#         "op": "find",
#         "db": "crm",
#         "collection": "customers",
#         "filter": {"country": "IN"},
#         "projection": {"name": 1, "email": 1}
#     }]"""
#     print("-------------------mongo query op----------------------------------")
#     print(mongo_query)
#     print("============="*10)
#     rows_mongo = parse_sql_lineage(mongo_query, "GDPR", "MONGO1", "VW_CUSTOMERS")
#     print(json.dumps(rows_mongo, indent=2))
#     print("===============endparsing===============================================================")
#     mongo_query2 =""" {
#   "query": {
#     "bool": {
#       "must": [
#         {
#           "range": {
#             "elasticUpdatedTs": {
#               "from": "##ELASTIC_START_TIME##",
#               "to": "##ELASTIC_END_TIME##",
#               "include_lower": "true",
#               "include_upper": "false",
#               "boost": 1
#             }
#           }
#         },
#         {
#           "match_phrase": {
#             "gkeys.olympusRegulation": "##OLYMPUS_REG##"
#           }
#         },
#         {
#           "match_phrase": {
#             "gstate.activeFlag": "*"
#           }
#         },
#         {
#           "match_phrase": {
#             "gkeys.factor": "DO"
#           }
#         },
#         {
#           "exists": {
#             "field": "gkeys.rolloverKey",
#             "adjust_pure_negative": "true",
#             "boost": 1
#           }
#         }
#       ]
#     }
#   }
# }"""
#     res =  parse_sql_lineage(mongo_query2, "GDPR", "MONGO1", "VW_CUSTOMERS")
#     print("--------------------------mongo db elastic query-----------------------------------------")
#     print(mongo_query2)
#     print("============="*10)
#     print(json.dumps(res, indent=2))
#     print("===============endparsing===============================================================")

    
#     normal_sql = """select c1,c2,c3,c4 as col_c4 from abc.test T where c1='123'"""
#     rows = parse_sql_lineage(
#         normal_sql,
#         regulation="SEC",
#         metadatakey="KEY123",
#         view_name="VW_SAMPLE"
#     )

#     import json
#     print("=====================this mnormal sql query ========================================")
#     print(json.dumps(rows, indent=2))
    q4 = """SELECT
                CASE WHEN a.amount > 100 THEN 'HIGH' ELSE 'LOW' END AS category
            FROM abc.table1 a
            WHERE a.status = 'A'
            GROUP BY a.amount
            HAVING SUM(a.amount) > 500 """
    # rows = parse_sql_lineage(
    #     q4,
    #     regulation="SEC",
    #     metadatakey="KEY123",
    #     view_name="VW_SAMPLE"
    # )

    # import json
    # print("=====================this mnormal sql query ========================================")
    # print(q4)
    # print("=============================================================")
    # print(json.dumps(rows, indent=2))
    print("=====================parse end ========================================")
    
    

    
#     # q7 = """ select *, test from (select abc.*, c.id as reg_id,c.emp as employee )emp_data"""
#     # rows = parse_sql_lineage(
#     #     q7,
#     #     regulation="SEC",
#     #     metadatakey="KEY123",
#     #     view_name="VW_SAMPLE"
#     # )

#     # import json
#     # print("=====================this TSR_TS_DATA sql query ========================================")
#     # print(json.dumps(rows, indent=2))