# Quickstart

**Server-side only.** A management key can change your whole business. Never put it in a browser, a mobile app or a repository.

## 1. Get a key

The owner opens **Settings → API Clients**, tab **Management API clients**, creates a client with only the permissions needed, and copies the secret. It is shown once.

## 2. Get a token

```bash
curl -u "$ZIMUN_CLIENT_ID:$ZIMUN_CLIENT_SECRET" -d grant_type=client_credentials https://api.zimun.online/oauth/token
```

The token lasts 15 minutes. Reuse it until it expires; token requests are limited to 60 a minute per IP.

## 3. Call

```bash
curl -H "Authorization: Bearer $TOKEN" https://api.zimun.online/api/v1/manage/organization
curl -H "Authorization: Bearer $TOKEN" "https://api.zimun.online/api/v1/manage/appointments?page_size=20"
```

## Operations

| Area | Operations | Permission |
|---|---|---|
| `/organization` | read, update | `manage:organization:*` |
| `/team-members` | list, create, read, update, delete | `manage:team:*` |
| `/services` | list, create, read, update, delete | `manage:services:*` |
| `/resources` | list, create, read, update, delete, utilization | `manage:resources:*` |
| `/appointments` | list, read, cancel, reschedule, attendance | `manage:appointments:*` |
| `/settings`, `/settings/mcp` | read; change the MCP switches | `manage:settings:*` |
| `/api-clients` | list, create, update, delete, rotate secret | `manage:api_clients:*` |

`GET` needs `read`, everything else `write`. Fields and schemas are in the [spec](../openapi/management.yaml).

## Rules

- The organization comes from the token. Do not send `organization_id`.
- Lists return `next_page_token`; pass it back as `page_token`. `page_size` goes up to 200.
- A key may make 600 requests an hour.
- `401`: get a new token. `403`: missing permission, a role or organization rule, or suspension; the message says which. `400`: a value was refused, or `organization_id` was sent. `404`: no such record. `409`: a time conflict. `422`: the request has the wrong shape, or a legal confirmation is missing. `429`: rate limit.
- A key is not limited by any person's role: within its permissions it acts like the owner. A key cannot create, change, rotate or delete a key with management permissions it does not hold itself (403). Still treat `manage:api_clients:write` as full access, because it can create further keys.

## Care

- Services take `location_ids`; team members and resources take `location_id`. Leave it out on create and the only active location is filled in. With several locations, a record created without one cannot be booked until you set it. Unknown or inactive ids are refused (400).
- Appointment `status` is `scheduled`, `rescheduled` or `cancelled`, or `onhold`: a temporary hold while a customer is booking. Rescheduling keeps the appointment id and the team member; a time outside that member's hours is refused with 409 `booking_conflict`.
- Attendance can be recorded only while attendance tracking is on (403 otherwise).
- Deleting a team member also removes their sign-in and calendar connection. Deletes are permanent, and do not cancel existing appointments or tell customers.
- Deactivating, deleting or rotating a key stops new tokens; one already issued works for up to 15 minutes.
- A team member's email address cannot be changed here when the member is linked to a sign-in account (403; use the settings screen), or when another account holds the address (400).
- Cancelling or rescheduling emails the customer.
- Appointment answers contain customers' names, email addresses and phone numbers.
- In appointment answers `end_time` includes the pause after the service.
- Catalogue prices and online payment are not generally available yet: leave the price fields alone.
- The API has no `Idempotency-Key` for management calls: after a lost answer, read before you retry.
