# PostgreSQL vs. our files (3-7)

Measured on: [[computer]], with [[number]] rows in `recommendations`

| | File or memory | PostgreSQL |
|---|---|---|
| Single-user lookup (median and p95) | | |
| Review search (median and p95) | | |
| Loading a new set of lists | | |
| Rolling back to the previous model | | |

| The same lookup in PostgreSQL | Plan (`Index Scan`, `Seq Scan`, ...) | Execution time |
|---|---|---|
| With the primary key | | |
| Without it | | |

For our service we'd use ... because ...

What would change our mind:
