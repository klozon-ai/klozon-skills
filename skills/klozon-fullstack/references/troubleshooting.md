# Troubleshooting Init and Install

Load only when a step in [new-site.md](new-site.md) fails.

- **`unauthorized: token is required`**: the directory is not an initialized workspace. Run the init in new-site.md; do not write standalone HTML and do not save raw tokens to custom files (only `<workspace>/.env`).
- **Starter list / download HTTP error**: set `--catalog <url>` (list) or `KLZ_STARTER_CATALOG` (init), use `KLZ_GITHUB_PROXY` for mirrors, use a verified `--offline` cache entry, or fall back to `--template none`. Ask the user before choosing.
- **`INVALID_BUNDLE` / industry-pack mismatch**: do not hand-extract tarballs, scan caches, or patch the Starter. Run `klz upgrade --check --format json` once; if already current, ask the user to pick another Starter (e.g. the catalog `default`) or `--template none`.
- **`ERR_PNPM_FETCH_404` for `@klozon-ai/*`**: these packages are public on npm. Check the registry/proxy config (`pnpm config get registry`, `.npmrc` scope overrides) and network; do not vendor tarballs or copy SDK source into `src/`.
- **Port in use**: pass another `--port`/`dev.apiPort` in `klozon.yaml` and keep the frontend API URL in sync.
- **Remote/manual deployments** (`--all=false` or non-SQLite): bootstrap the token separately and write `KLZ_TOKEN` to `.env` (mode 0600):
  ```bash
  klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
  klz token init --secret-file ./bootstrap.secret --format json
  ```
  then delete `./bootstrap.secret`.
