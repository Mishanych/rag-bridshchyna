CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS chunks (
    id             SERIAL PRIMARY KEY,
    issue          INT  NOT NULL,
    article_author TEXT,
    article_title  TEXT,
    page           INT  NOT NULL,
    chunk_index    INT  NOT NULL,
    content        TEXT NOT NULL,
    embedding      vector(768) NOT NULL,
    embed_model    TEXT NOT NULL,
    UNIQUE (issue, page, chunk_index)
);