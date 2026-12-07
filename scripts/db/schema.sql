-- Step 4 W4: single-database schema for the module-2 knowledge layer.
-- Cards, chunks, entities, edges and vectors live together; originals stay on disk.
-- Run with:  psql "$DATABASE_URL" -f scripts/db/schema.sql

CREATE EXTENSION IF NOT EXISTS vector;

DROP TABLE IF EXISTS edges CASCADE;
DROP TABLE IF EXISTS entities CASCADE;
DROP TABLE IF EXISTS chunk_vectors CASCADE;
DROP TABLE IF EXISTS chunks CASCADE;
DROP TABLE IF EXISTS cards CASCADE;
DROP TABLE IF EXISTS originals CASCADE;
DROP TABLE IF EXISTS build_records CASCADE;

-- 1. originals: files stay on disk, the database keeps path + checksum only
CREATE TABLE originals (
  doc_id      text PRIMARY KEY,
  path        text NOT NULL,
  sha256      text,
  source_url  text,
  fetched_at  date,
  licence     text
);

-- 2. cards: table rows, formula cards and method paragraphs share one table
CREATE TABLE cards (
  card_id       text PRIMARY KEY,
  doc_id        text NOT NULL REFERENCES originals(doc_id),
  card_type     text NOT NULL CHECK (card_type IN ('table_row','formula','method_paragraph','manual_section')),
  text          text NOT NULL,
  payload       jsonb NOT NULL DEFAULT '{}'::jsonb,
  page          integer,
  bbox          double precision[],
  review_status text NOT NULL DEFAULT 'ai_assisted_draft_pending_project_review',
  card_review   text NOT NULL DEFAULT 'not_reviewed'
);
CREATE INDEX cards_doc_idx  ON cards (doc_id);
CREATE INDEX cards_type_idx ON cards (card_type);

-- 3. chunks: the retrieval blocks from kb_v2, kept separate from cards
CREATE TABLE chunks (
  chunk_id     text PRIMARY KEY,
  doc_id       text NOT NULL REFERENCES originals(doc_id),
  parent_id    text,
  text         text NOT NULL,
  index_text   text NOT NULL,
  section_path text[],
  pdf_pages    integer[],
  segment_ids  text[],
  caveats      text[],
  held_nearby  boolean DEFAULT false
);
CREATE INDEX chunks_doc_idx ON chunks (doc_id);

CREATE TABLE chunk_vectors (
  chunk_id  text PRIMARY KEY REFERENCES chunks(chunk_id) ON DELETE CASCADE,
  embedding vector(1024) NOT NULL
);
CREATE INDEX chunk_vectors_hnsw ON chunk_vectors
  USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 200);

-- 4. entities and edges (adjacency tables; no graph database)
CREATE TABLE entities (
  node_id text PRIMARY KEY,
  kind    text NOT NULL CHECK (kind IN ('system','method','software','threshold','result')),
  name    text NOT NULL
);
CREATE INDEX entities_kind_idx ON entities (kind);
CREATE INDEX entities_name_idx ON entities (lower(name));

CREATE TABLE edges (
  edge_id   bigserial PRIMARY KEY,
  source    text NOT NULL REFERENCES entities(node_id),
  target    text NOT NULL REFERENCES entities(node_id),
  relation  text NOT NULL CHECK (relation IN ('uses','reports','studies')),
  card_id   text REFERENCES cards(card_id),
  doc_id    text,
  page      integer,
  bbox      double precision[],
  quote     text,
  review    jsonb
);
CREATE INDEX edges_source_idx ON edges (source);
CREATE INDEX edges_target_idx ON edges (target);
CREATE INDEX edges_card_idx   ON edges (card_id);

-- 5. build_records: one row per import batch, for reconciliation
CREATE TABLE build_records (
  batch_id      bigserial PRIMARY KEY,
  kind          text,
  inputs_sha256 jsonb,
  counts        jsonb,
  created_at    timestamptz DEFAULT now()
);
