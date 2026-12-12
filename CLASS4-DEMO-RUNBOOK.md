# Class 4 Instructor Runbook — BrightClean Image Recognition + WebMCP

## Start and open

```bash
cd /home/jianl/class3-san-jose-cleaning-demo
./start-demo.sh
```

Open `http://127.0.0.1:8188/#ai-demo`. The demo is localhost-only. Use fictional contact details and a non-sensitive room image.

## Demo A — Image recognition (5–7 minutes)

1. Point out the boundary statement: the result describes visible details only; it is not a quote, inspection, diagnosis, or safety determination.
2. Choose a JPEG, PNG, or WebP image no larger than 4 MiB.
3. Click **Analyze visible details**.
4. Review the four output layers:
   - provider used;
   - visible observations;
   - confidence;
   - limitations and safety note.
5. Ask students what could be outside the frame, obscured, or poorly lit.
6. Explain that the API key remains server-side. If no compatible model is configured, the deterministic mock keeps the teaching flow operational.

**Teaching point:** AI output becomes safer when scope, uncertainty, and human verification are part of the product—not merely added to the prompt.

## Demo B — WebMCP read-only tools (4–5 minutes)

1. Click **Service catalog** and identify the fixed BrightClean site identity and fictional-demo notice.
2. Enter `95112`, click **Check ZIP**, and explain that the result is a demo-area lookup—not availability or booking.
3. Click **Service policy** and review the explicit boundaries.
4. Explain the tool contract: fixed names, strict input schemas, no arbitrary CRM queries, no user-selected tenant/site ID.

## Demo C — Confirmation-gated CRM write (4–6 minutes)

1. Keep the fictional default visitor details or enter other fictional data.
2. Click **Preview CRM inquiry**.
3. Show `confirmation_required`, the normalized preview, five-minute expiry, and the notice that no booking occurs.
4. Emphasize that preview performs **zero CRM writes**.
5. Click **Confirm one CRM inquiry** only after reviewing the preview.
6. Show the opaque `BC-…` reference. Internal CRM IDs and CRM browsing are never exposed.
7. Explain that changed, invalid, expired, or reused payload/token combinations are rejected or handled idempotently.

**Teaching point:** a consequential tool should separate intent collection, preview, explicit confirmation, and execution.

## Optional protocol demonstration

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"check_service_area","arguments":{"zip_code":"95112"}}}' \
  | python3 scripts/brightclean_mcp.py --memory
```

This uses the stdio MCP adapter with an in-memory CRM, so the protocol demonstration does not modify classroom data.

## Recovery and verification

- If the model call fails, the image demo falls back to deterministic mock output.
- If a button reports a connection error, restart with `./stop-demo.sh && ./start-demo.sh`.
- Run the complete suite with `python3 -m unittest discover -s tests -v`.
- Stop services after class with `./stop-demo.sh`.

## Safety checklist

- Do not upload faces, addresses, documents, or other sensitive images.
- Do not present observations as facts beyond the visible image.
- Do not call the inquiry confirmation step without telling students it creates one fictional CRM lead.
- Do not expose the localhost ports through a public proxy.
- Do not claim that the inquiry is a booking, estimate, or guarantee of availability.
