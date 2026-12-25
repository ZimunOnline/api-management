# Zimun management API

Documentation and OpenAPI spec for managing a [Zimun](https://zimun.online) business over REST: organization, team, services, resources, appointments, settings and API keys. 31 operations under `https://api.zimun.online/api/v1/manage`.

There are **no client libraries** here yet. Use the spec with your own HTTP client or code generator. For booking appointments, see [api-booking](https://github.com/ZimunOnline/api-booking).

The API is part of the **Pro and Advanced** plans.

## Contents

| | |
|---|---|
| [docs/quickstart.md](docs/quickstart.md) | key, token, first calls, rules |
| [openapi/management.yaml](openapi/management.yaml) | the management part of the live spec |
| [llms.txt](llms.txt) | index for assistants |

`openapi/management.yaml` is rebuilt from <https://api.zimun.online/openapi.json> by `scripts/sync_openapi.py`.

Prefer an AI assistant to writing code? See [mcp-management](https://github.com/ZimunOnline/mcp-management).

## Zimun

- Website: <https://zimun.online>
- Terms and Conditions: <https://zimun.online/en/tc>
- Data processing agreement: <https://zimun.online/en/avv>
- Privacy Policy: <https://zimun.online/en/privacy>
- Impressum (provider details): <https://zimun.online/en/impressum>

## Licence

MIT, see [`LICENSE`](LICENSE). This covers the text, the code and the OpenAPI subset in this repository, not Zimun's service, its Terms or its trademarks.
