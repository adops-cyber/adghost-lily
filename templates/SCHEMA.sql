-- Schema template
-- Replace placeholders before use.

CREATE TABLE example_entities (
  id BIGINT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
  public_id UUID DEFAULT gen_random_uuid() UNIQUE,
  name TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active',
  metadata JSONB NOT NULL DEFAULT '{}',
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  deleted_at TIMESTAMPTZ,
  CONSTRAINT example_entities_status_check CHECK (status IN ('active', 'inactive'))
);

CREATE INDEX idx_example_entities_status ON example_entities(status) WHERE deleted_at IS NULL;
