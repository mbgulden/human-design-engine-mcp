#!/bin/sh
# Register a free key (shown once; open the emailed verification link),
# then check usage and revoke. Keep the key server-side.
curl -X POST https://api.humandesignengine.com/v1/keys/register \
  -H "Content-Type: application/json" \
  -d '{"email":"you@example.com","name":"my-agent","scopes":["rest","mcp"]}'
# export HD_API_KEY=hd_...
curl https://api.humandesignengine.com/v1/keys/status -H "X-API-Key: $HD_API_KEY"
# curl -X DELETE https://api.humandesignengine.com/v1/keys/revoke -H "X-API-Key: $HD_API_KEY"
