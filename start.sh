#!/bin/sh
set -eu
: "${PUBLIC_ORIGIN:?Set PUBLIC_ORIGIN to the public HTTPS URL}"
: "${LIGHTHOUSE_DB:?Set LIGHTHOUSE_DB to the database path on the persistent volume}"
: "${RAILWAY_VOLUME_MOUNT_PATH:?Attach a persistent Railway volume before starting}"
case "$PUBLIC_ORIGIN" in https://*) ;; *) echo "PUBLIC_ORIGIN must use HTTPS" >&2; exit 1 ;; esac
case "$LIGHTHOUSE_DB" in "$RAILWAY_VOLUME_MOUNT_PATH"/*) ;; *) echo "Database must be on the mounted volume" >&2; exit 1 ;; esac
test -d "$RAILWAY_VOLUME_MOUNT_PATH" && test -w "$RAILWAY_VOLUME_MOUNT_PATH" || { echo "Volume is not writable" >&2; exit 1; }
umask 077
exec gunicorn --bind "0.0.0.0:${PORT:-8000}" --workers 2 --timeout 15 --limit-request-line 2048 --limit-request-fields 50 --limit-request-field_size 4096 app:app
