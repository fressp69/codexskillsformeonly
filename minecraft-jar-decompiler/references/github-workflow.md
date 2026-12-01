# GitHub reference workflow

The user has identified `fressp69/minecraft-reference-assets` as a visual reference library and `fressp69/minecraft-reference-source` as the technical archive. Treat both as private. Inspect the actual repository before relying on its structure. Never modify the visual repository unless explicitly asked.

Before saving technical results, verify authorization for the specific JAR and the requested destination. Calculate SHA-256; search exact-hash metadata; inspect destination collisions. Organize under `original-jars/`, `decompiled-source/`, `extracted-resources/`, `class-indexes/`, `technical-analysis/`, and `source-metadata/`, grouped by plugin/version/hash. Preserve package paths; never overwrite silently. Review files for credentials and unsafe content.

Use the connected GitHub integration or authenticated Git tool only if available. Review the planned diff, make a descriptive commit, and verify the remote result. Never force-push, make a repository public, or bypass file limits. `scripts/publish_results.py` copies into the canonical category folders under a hash-specific local staging tree; it does not commit or upload. If remote upload is unavailable, offer a ZIP via `scripts/package_results.py` and PowerShell commands for the user to place its contents under `$HOME\Downloads\minecraft-reference-source`.
