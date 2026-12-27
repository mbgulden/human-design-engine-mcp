# Human Design Engine MCP — thin client shell

Exact Human Design chart calculation for your AI agent — calculate first,
explain second.

This repository is a **thin MIT-licensed client shell**: docs, connection
examples, and directory metadata only. It contains no engine, corpus, or
server code. The hosted service, calculation engine, and reference corpus
are not licensed by this repository.

## Hosted endpoint (live)

- MCP streamable HTTP: `https://mcp.humandesignengine.com/mcp`
- MCP over SSE: `https://mcp.humandesignengine.com/sse`
- 26 tools: natal charts, transits, synastry/relationship, bodygraph,
  gate/channel/center reference lookups, and more (`tools/list` is the
  live catalog).
- Auth: bearer API key. Register a free key (no card), open the
  verification link emailed to you, then connect:

```bash
curl -X POST https://api.humandesignengine.com/v1/keys/register \
  -H "Content-Type: application/json" \
  -d '{"email":"you@example.com","name":"my-agent","scopes":["rest","mcp"]}'
```

```json
{
  "mcpServers": {
    "human-design-engine": {
      "url": "https://mcp.humandesignengine.com/mcp",
      "headers": { "Authorization": "Bearer <your verified key>" }
    }
  }
}
```

Keep the key server-side, never in browser code.

## Metering and pricing

One unit meter shared with the REST API, charged before a tool runs:
1 unit a standard call, 5 units a heavy call (relationship/synastry,
composite, penta, transits, batch, reports). Hard stop at the monthly
cap; per-minute rate limit by tier.

| Plan | Price | Included | Rate |
|---|---|---|---|
| Free | $0 | 250 units/month | 100/min |
| Plus | $7/month | 1,000 units/month | 250/min |
| Builder | $49/month | 10,000 units/month | 500/min |
| Growth | $199/month | 50,000 units/month | 1,000/min |

Usage: `GET https://api.humandesignengine.com/v1/keys/status` with
`X-API-Key`. Revoke: `DELETE /v1/keys/revoke`.

## Examples

- `examples/claude-desktop.json` — remote SSE client config shape
- `examples/curl.sh` — register, status, revoke
- `examples/python_sse.py` — minimal SSE JSON-RPC client (stdlib only)

## Docs and support

- Landing/quickstart: https://mcp.humandesignengine.com/
- Developer docs: https://humandesignengine.com/docs/
- API tutorial: https://humandesignengine.com/docs/api-tutorial/
- Pricing: https://humandesignengine.com/pricing/
- Support: michael@humandesignengine.com

## License

MIT for this shell repository only (see LICENSE). The Human Design
Engine hosted service, engine, and corpus are proprietary and are not
licensed under MIT.
