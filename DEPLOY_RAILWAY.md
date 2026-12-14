# Publish Lighthouse on Railway

This is a public Python web service, not a static site. The production entry point is start.sh; it never arms the notebook. The original app and local tests are unchanged.

1. Create a Railway project from AlexanderJson/lighthouse, branch main, using a regular service (not a static Website).
2. Attach a persistent volume mounted at /data. Use a single replica. The startup script refuses to run without a writable volume.
3. Generate an HTTPS public domain in the service networking settings.
4. Set service variables PUBLIC_ORIGIN=https://YOUR-ACTUAL-DOMAIN and LIGHTHOUSE_DB=/data/lighthouse.sqlite3. Railway injects PORT and RAILWAY_VOLUME_MOUNT_PATH.
5. Set the custom start command to sh start.sh and the health check path to /api/status. Deploy. The requirements file installs the pinned Gunicorn production server.
6. Verify HTTPS, /api/status (open must initially be false with a fresh database), the research page, /robots.txt and /sitemap.xml. Do not start the experiment until the public deployment is checked. Verify that infrastructure does not retain request bodies or sensitive headers; configure proxy abuse limits where available and monitor costs. If logging or isolation is unsuitable, do not open public writes.

## Owner controls

From an authenticated SSH session in the deployed Railway service (not a local shell with environment variables injected), run:

    python app.py status
    python app.py arm
    python app.py close

The arm command is optional and starts the one-hour write window exactly once per database. It is not executed during builds or deployments. A fresh database begins read-only. Re-deploying with the same volume preserves the deadline and messages. Emergency removal: python app.py purge-messages. This closes writes and removes active messages, not external copies or backups.

## Pilot limits

Gunicorn access logging is off by default. Railway and its proxy may retain platform logs; review settings before opening writes. Use only a dedicated isolated service and no unrelated credentials. The regex filter is not a guarantee of privacy. A shared rate limit and the 300-message cap bound accepted messages, but do not prevent network-level abuse. Confirm account usage limits before going live. This hosting configuration has not been integration-tested on Railway.
