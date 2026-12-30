# PostgreSQL against our files (3-7)

Measured on: [[computer]], with [[number]] rows in `recommendations`

| | File or memory | PostgreSQL |
|---|---|---|
| Looking up one user, median and p95 | | |
| Review search, median and p95 | | |
| Loading a new set of lists | | |
| Going back to the old model | | |

| The same lookup in PostgreSQL | Plan (`Index Scan`, `Seq Scan`, ...) | Execution time |
|---|---|---|
| With the primary key | | |
| Without it | | |

For our service we'd use ... because ...

What would change our mind:
