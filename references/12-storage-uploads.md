# 12 — Storage and File Upload Security

<tldr>Treat every uploaded file as hostile.</tldr>

## Goal

Treat every uploaded file as hostile.

## File Upload Checklist

- Allowlist file extensions.
- Validate MIME type.
- Check magic bytes where possible.
- Enforce size limits.
- Rename files to random IDs.
- Store outside executable directories.
- Never execute uploaded files.
- Block PHP, JS, HTML, SVG unless sanitized and intentionally supported.
- Strip metadata when needed.
- Use object storage/CDN.
- Use signed URLs for private files.
- Scan for malware when risk requires it.
- Log upload events.
- Rate-limit uploads.

## Storage Design

- Public assets bucket
- Private user files bucket
- Temporary upload bucket
- Retention rules
- Deletion rules
- Backup rules

## Prompt

```md
Create a secure file upload and storage design.
Include allowed file types, MIME/magic-byte checks, size limits, random filenames, object storage, signed URLs, public/private buckets, malware risk, metadata stripping, rate limits, audit logs, and deletion rules.
```
