-- The tables of exercise 3-7. (given) create_tables in database.py runs this, and you can run it again safely.

-- One row each time we load a set of lists.
CREATE TABLE IF NOT EXISTS model_runs (
    run_id     integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    model      text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    active     boolean NOT NULL DEFAULT false
);

-- At most one run can be active. PostgreSQL checks this for every row it changes, not at the end.
CREATE UNIQUE INDEX IF NOT EXISTS one_active_run ON model_runs (active) WHERE active;

-- The primary key is also the index that finds the list of one user.
CREATE TABLE IF NOT EXISTS recommendations (
    run_id     integer NOT NULL REFERENCES model_runs ON DELETE CASCADE,
    user_id    text NOT NULL,
    rank       smallint NOT NULL CHECK (rank >= 1),
    product_id text NOT NULL,
    score      double precision NOT NULL,
    PRIMARY KEY (run_id, user_id, rank)
);

-- No review texts in here, only what the search needs. E5 vectors have 384 numbers and the --hash ones 256,
-- so the column has no fixed size. With one model you'd write vector(384), and an HNSW index needs that.
CREATE TABLE IF NOT EXISTS review_vectors (
    review_id    text PRIMARY KEY,
    product_id   text NOT NULL,
    timestamp_ms bigint NOT NULL,
    embedding    vector NOT NULL
);
CREATE INDEX IF NOT EXISTS review_vectors_product ON review_vectors (product_id);
