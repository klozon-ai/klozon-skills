# Troubleshooting Init and Install

Use for initialization failures or an existing site with missing access.

- **Missing token or forbidden** — locate klozon.yaml and verify the selected environment, Agent and scope without printing credentials. Never reinitialize a site to restore access. If the workspace already exists, restore credentials through its operator.
- **Starter list / download HTTP error**: set `--catalog <url>` (list) or `KLZ_STARTER_CATALOG` (init), use `KLZ_GITHUB_PROXY` for mirrors, use a verified `--offline` cache entry, or fall back to `--template none`. Ask the user before choosing.
- **`INVALID_BUNDLE` / industry-pack mismatch**: do not hand-extract tarballs, scan caches, or patch the Starter. Run `klz upgrade --check --format json` once; if already current, ask the user to pick another Starter (e.g. the catalog `default`) or `--template none`.
- **`ERR_PNPM_FETCH_404` for `@klozon-ai/*`**: these packages are public on npm. Check the registry/proxy config (`pnpm config get registry`, `.npmrc` scope overrides) and network; do not vendor tarballs or copy SDK source into `src/`.
- **Port in use**: pass another `klz dev --api-port` or `dev.apiPort` in `klozon.yaml` and keep the frontend API URL in sync.
- **Remote/manual deployments** — only for a verified fresh database, use the server bootstrap workflow in [release.md](release.md). If a manual token is necessary, the operator must provision it out of band. Never capture token init output in an Agent transcript.
