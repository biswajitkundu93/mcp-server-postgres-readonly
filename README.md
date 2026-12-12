# mcp-server-postgres-readonly

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A **read-only PostgreSQL MCP server** designed for safe AI-assisted database exploration, `EXPLAIN ANALYZE` query-plan inspection, and automatic PII column masking.

## ✨ Features
- **Strict Read-Only Enforcement:** Rejects `INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, and `TRUNCATE` statements before execution.
- **Automatic PII Masking:** Redacts sensitive columns (`email`, `phone`, `ssn`, `password_hash`) in query results.
- **Row-Limit Guardrails:** Enforces a configurable maximum row cap (`MAX_ROWS = 100`) to prevent context overflow.
- **Query Plan Inspection:** Run `EXPLAIN` safely to diagnose slow queries and missing indexes.

## 🚀 Quick Start

```bash
pip install mcp psycopg[binary]
export DATABASE_URL="postgresql://user:pass@localhost:5432/mydb"
python server.py
```

## 🛠️ Available Tools
| Tool | Description |
| :--- | :--- |
| `run_readonly_query` | Executes a validated `SELECT` query with automatic row limits and PII masking. |
| `explain_query` | Returns the PostgreSQL execution plan (`EXPLAIN`) for a `SELECT` query. |
| `list_tables` | Lists all public tables and approximate row counts. |

## 📄 License
MIT © [Biswajit Kundu](https://biswajitkundu.com)
