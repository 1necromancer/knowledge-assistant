# Architectural Decisions and Trade-offs

## 1. Storing Uploaded File Bytes in PostgreSQL (`document_files`)
- **Decision:** Store raw uploaded file bytes in a separate `document_files` table (`content BYTEA`, `size`, `content_type`) keyed by `document_id` (PK/FK to `documents.id`), and pass only `document_id` through queue messages.
- **Trade-offs:** Keeps `documents` status queries lightweight and avoids configuring a shared filesystem volume between `api` and `worker`. In production at larger file sizes or higher volume, object storage (S3/MinIO) is preferable to avoid bloating PostgreSQL WAL and table size with binary blobs.

## 2. Package Management with `uv` and Locked Dependencies
- **Decision:** Use `uv` with a committed `uv.lock` and a multi-stage `Dockerfile` running as a non-root user.
- **Trade-offs:** Deterministic builds and fast dependency installation, at the cost of keeping `uv.lock` updated when `pyproject.toml` changes.

## 3. Rejecting Default `API_KEY` Outside `local`
- **Decision:** `Settings` allows the default development `API_KEY` only when `APP_ENV=local` and fails fast on startup in any other environment if an explicit `API_KEY` is not configured.
- **Trade-offs:** Prevents accidental deployment with a known placeholder secret, while keeping local onboarding friction low.