# Message attachments — download and text extraction

Status: proposed, 2026-12-09.

## Context and goal

School messages can contain essential information only in an attached PDF. `read_message` already exposes attachment names and download URLs, but `raw_get` decodes non-JSON responses as text and corrupts binary files. The scheduled school digest therefore cannot read the document or forward its original.

## Requirements

- Add a read-only `ipasen_get_attachment` MCP tool. Resolve an attachment from a valid message ID and attachment identifier (or its existing URL, validated against that message). Download through the existing authenticated iPasen client using the original bytes, preserving token renewal and error handling. Do not fetch arbitrary URLs.
- Return a portable JSON document: `filename`, `mime_type`, `size_bytes`, `content_base64` (standard Base64 of the original bytes). This is the shared payload for the [Telegram document delivery change](https://github.com/onogai/agent-switchboard-telegram/blob/main/docs/change-requests/document-delivery.md).
- Add a text-only `ipasen_read_attachment` operation for text-bearing PDFs. Return bounded extracted text, filename and an explicit extraction status/truncation indicator. Unsupported formats or scanned PDFs without extractable text must be reported honestly; OCR is out of scope.
- Bound download and output sizes; start with a proposed 1 MiB original-file limit, adjusted if the existing end-to-end MCP/Executor limits require it. Reject oversized files explicitly. Do not log attachment contents or credentials. Neither operation marks messages as read or changes the digest checkpoint.
- Preserve existing tools and behavior. No workflow changes, shared file service or new infrastructure in this request.

## Acceptance

1. A real school PDF (approximately 250 KB) downloads without corruption, and Base64 decoding reproduces the original bytes exactly.
2. Its readable text, including dates and requirements, is returned by the text-only tool; unsupported or failed extraction is explicit.
3. Invalid attachment references, unauthorized downloads and oversized files fail safely. Existing tests remain green; add focused binary and text extraction tests.
4. Verify that the bounded payload passes through Switchboard MCP and a deterministic Executor step without involving the LLM. Document limits and any real integration check still pending.

Implementation and production deployment are separate from this request.
