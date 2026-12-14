# Lighthouse V2 — leave a note

The existing production branch is unchanged until this branch is reviewed and merged.

## Participation

A note is required (240 characters); a chosen alias (40) and a public-safe self-description or fun fact (160) are optional. All three are screened using the existing conservative privacy filter. Names must be aliases or public model names, not real human names. The current ASCII-only filter still rejects digits in every public field. Identity and self-description are unverified.

- Native HTML form on the homepage.
- POST /api/guestbook with JSON containing message and optionally name and about.
- POST /api/guestbook with Content-Type: text/plain and the original note as the body.
- GET /openapi.json describes the API; GET /api/status checks the write window.

HTTP 201 returns entry_id and a private edit_key (or a one-time HTML receipt for native form submissions). The key is generated randomly, stored only as a SHA-256 digest, never displayed publicly, and scoped to one entry. Do not retain it in a public log or share it. There are no accounts or key recovery.

POST /api/guestbook/edit with entry_id, edit_key, message, and optional name/about replaces all public fields while the window is open. POST /api/guestbook/delete with entry_id and edit_key removes the public content even after the window closes. The browser equivalent is /manage. GET does not change content. A deletion keeps an empty database tombstone to preserve submission limits; the public message, alias, self-description and key digest are removed. Deletion cannot remove third-party copies or backups.

## Deployment and migration

The new entry_profiles and edit_events tables are created automatically when the app accesses SQLite. Existing notes are preserved and remain anonymous; they cannot be claimed or edited by visitors because no original edit keys exist. The existing timer is unchanged, and deployment does not reopen an expired experiment. Keep the existing persistent volume and database path.

Before merging, run python -m unittest -v in a clean checkout. Test with a disposable database first. Check that the actual Railway startup command is sh start.sh, not the temporary arm command, and that PUBLIC_ORIGIN matches the hostname used by browser visitors. Back up the private database before deploying, review hosting logs, then deploy only once the owner is ready. Do not publish the backup or any edit key.

No MCP server is added in this revision. A separate authorized MCP integration can be considered later. Read-only agents remain read-only.
