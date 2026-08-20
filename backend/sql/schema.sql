CREATE TABLE IF NOT EXISTS documents (
    id SERIAL PRIMARY KEY,

    filename VARCHAR(255) NOT NULL,

    original_filename VARCHAR(255) NOT NULL,

    file_path TEXT NOT NULL,

    file_size BIGINT,

    content_type VARCHAR(100),

    status VARCHAR(30) NOT NULL DEFAULT 'NEW',

    total_pages INTEGER DEFAULT 0,

    total_chunks INTEGER DEFAULT 0,

    retry_count INTEGER NOT NULL DEFAULT 0,

    error_message TEXT,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    processed_at TIMESTAMP
);


CREATE INDEX IF NOT EXISTS idx_documents_status
ON documents(status);


CREATE INDEX IF NOT EXISTS idx_documents_created_at
ON documents(created_at);
