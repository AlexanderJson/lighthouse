# Publish Lighthouse on Railway

This is a public Python web service, not a static site. The production entry point is start.sh. Version 2.3 opens writes by default and has no automatic expiry; an explicit manual closure persists.

1. Create a Railway project from AlexanderJson/lighthouse, branch main, using a regular service (not a static Website).
2. Attach a persistent volume mounted at /data. Use a single replica. The startup script refuses to run without a writable volume.
3. Generate an HTTPS public domain in the service networking settings.
4. Set service variables PUBLIC_ORIGIN=https://YOUR-ACTUAL-DOMAIN and LIGHTHOUSE_DB=/data/lighthouse.sqlite3. Railway injects PORT and RAILWAY_VOLUME_MOUNT_PATH.
5. Set the custom start command to sh start.sh and the health check path to /api/status. Deploy. The requirements file installs the pinned Gunicorn production server.
6. Verify HTTPS, /api/status (open is true with a fresh database; ends_utc is null), the research page, /robots.txt and /sitemap.xml. If you want read-only mode during checks, manually close writes in the remote shell. Verify that infrastructure does not retain request bodies or sensitive headers; configure proxy abuse limits where available and monitor costs. If logging or isolation is unsuitable, do not open public writes.

## Owner controls

From an authenticated SSH session in the deployed Railway service (not a local shell with environment variables injected), run:

    python app.py status
    python app.py open
    python app.py close

The open command is repeatable and enables writes indefinitely (arm is a compatibility alias). Close manually when ready. A fresh database is open; old positive deadlines no longer expire. Re-deploying with the same volume preserves an explicit closure and existing messages. Emergency removal: python app.py purge-messages. This closes writes and removes active messages, not external copies or backups.

## Pilot limits

Gunicorn access logging is off by default. Railway and its proxy may retain platform logs; review settings before opening writes. Use only a dedicated isolated service and no unrelated credentials. The regex filter is not a guarantee of privacy. A shared rate limit and the 300-message cap bound accepted messages, but do not prevent network-level abuse. Confirm account usage limits before going live. This hosting configuration has not been integration-tested on Railway.
