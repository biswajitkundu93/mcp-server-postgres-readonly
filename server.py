"""Guardrailed Read-Only PostgreSQL MCP Server with PII Masking."""

import os
import re
import psycopg
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("postgres-readonly")

FORBIDDEN_KEYWORDS = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|CREATE|GRANT|REVOKE)\b",
    re.IGNORECASE,
)
PII_COLUMNS = {"email", "phone", "mobile", "ssn", "password", "password_hash", "token"}
MAX_ROWS = 100


def _validate_select(sql: str) -> None:
    stripped = sql.strip().rstrip(";")
    if not stripped.lower().startswith("select"):
        raise ValueError("Only SELECT queries are permitted.")
    if FORBIDDEN_KEYWORDS.search(stripped):
        raise ValueError("Query contains forbidden write/DDL keywords.")


def _mask_row(columns: list[str], row: tuple) -> dict:
    return {
        col: ("***REDACTED***" if col.lower() in PII_COLUMNS and val is not None else val)
        for col, val in zip(columns, row)
    }


@mcp.tool()
def run_readonly_query(sql: str) -> dict:
    """Execute a read-only SELECT query with row-limit and PII masking."""
    _validate_select(sql)
    dsn = os.environ.get("DATABASE_URL", "")
    if not dsn:
        return {"error": "DATABASE_URL environment variable is not set."}

    with psycopg.connect(dsn, options="-c default_transaction_read_only=on") as conn:
        with conn.cursor() as cur:
            cur.execute(f"SELECT * FROM ({sql.rstrip(';')}) AS sub LIMIT {MAX_ROWS}")
            cols = [desc.name for desc in cur.description]
            rows = [_mask_row(cols, r) for r in cur.fetchall()]
    return {"row_count": len(rows), "rows": rows}


@mcp.tool()
def explain_query(sql: str) -> dict:
    """Return the PostgreSQL EXPLAIN plan for a SELECT query."""
    _validate_select(sql)
    dsn = os.environ.get("DATABASE_URL", "")
    if not dsn:
        return {"error": "DATABASE_URL environment variable is not set."}

    with psycopg.connect(dsn, options="-c default_transaction_read_only=on") as conn:
        with conn.cursor() as cur:
            cur.execute(f"EXPLAIN {sql.rstrip(';')}")
            plan = [row[0] for row in cur.fetchall()]
    return {"plan": plan}


if __name__ == "__main__":
    mcp.run()
