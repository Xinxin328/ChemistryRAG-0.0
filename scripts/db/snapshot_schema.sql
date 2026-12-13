-- Additive migration for document revision history. The existing tables serve live queries.
CREATE TABLE IF NOT EXISTS card_vectors (
  card_id   text PRIMARY KEY REFERENCES cards(card_id) ON DELETE CASCADE,
  embedding vector(1024) NOT NULL
);
CREATE INDEX IF NOT EXISTS card_vectors_hnsw ON card_vectors
  USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 200);

CREATE TABLE IF NOT EXISTS kb_document_snapshots (
  snapshot_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  batch_id     uuid NOT NULL,
  doc_id       text NOT NULL,
  kind         text NOT NULL CHECK (kind IN ('manual', 'paper')),
  action       text NOT NULL CHECK (action IN ('baseline', 'publish', 'retire', 'restore')),
  restored_from bigint REFERENCES kb_document_snapshots(snapshot_id),
  inputs       jsonb NOT NULL,
  embedding    jsonb,
  state        jsonb NOT NULL,
  created_at   timestamptz NOT NULL DEFAULT now(),
  UNIQUE (doc_id, snapshot_id)
);

CREATE TABLE IF NOT EXISTS kb_document_heads (
  doc_id       text PRIMARY KEY,
  snapshot_id  bigint NOT NULL,
  FOREIGN KEY (doc_id, snapshot_id) REFERENCES kb_document_snapshots(doc_id, snapshot_id)
);
