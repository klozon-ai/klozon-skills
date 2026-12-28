# Troubleshooting Init and Install

Use for initialization failures or an existing site with missing access.

Run `klz doctor --dir <dir> --format json` and inspect every issue. Keep the selected profile for all commands. Never turn a failed diagnosis into automatic reinitialization.

| Code | Recovery |
| --- | --- |
| NO_WORKSPACE, DIRECTORY_MISSING | Verify the intended directory. Only create a fresh project on request. |
| ENV_INVALID, INVALID_WORKSPACE | Correct the profile or klozon.yaml before accessing data. |
| TOKEN_MISSING, TOKEN_INVALID, AGENT_MISMATCH, AGENT_INACTIVE | Restore the intended identity with the operator. |
| SITE_DENIED, PERMISSION_DENIED | Check the target site and role using `--require`. Do not elevate to admin. |
| DEPENDENCIES_MISSING | Run the indicated install in data.frontend and repeat doctor. |
| ENGINE_INCOMPATIBLE, MIGRATIONS_PENDING | Match the engine version or request the appropriate migration role. |
| DB_MISSING, DB_UNAVAILABLE | Verify the intended database before any write. |

- **Missing token or forbidden** — locate klozon.yaml and verify the selected environment, Agent and scope without printing credentials. Never reinitialize a site to restore access. If the workspace already exists, restore credentials through its operator.
- **Starter list / download HTTP error**: set `--catalog <url>` (list) or `KLZ_STARTER_CATALOG` (init), use `KLZ_GITHUB_PROXY` for mirrors, use a verified `--offline` cache entry, or fall back to `--headless`. Ask the user before choosing.
- **`INVALID_BUNDLE` / industry-pack mismatch**: do not hand-extract tarballs, scan caches, or patch the Starter. Run `klz upgrade --check --format json` once; if already current, ask the user to pick another Starter (e.g. the catalog `default`) or `--headless`.
- **`ERR_PNPM_FETCH_404` for `@klozon-ai/*`**: these packages are public on npm. Check the registry/proxy config (`pnpm config get registry`, `.npmrc` scope overrides) and network; do not vendor tarballs or copy SDK source into `src/`.
- **Slow CLI downloads on macOS or Linux** — use the official versioned installer. The archive-aware script verifies both the archive and executable. Keep checksum failures blocking. If available in the script, `KLZ_DOWNLOAD_TIMEOUT` bounds all payload attempts in seconds. Pass it to the installer shell. Configure only trusted mirrors with `KLZ_GITHUB_PROXY`. Check the exact version and executable after installation.
- **Slow dependency preflight** — keep the verified pnpm store. After checking that no site was created, retry the same command. If a workspace already exists, inspect it with `klz doctor --intent build --format json` and follow its recovery guidance. Never clear the lockfile, relax integrity checks, or publish private registry URLs. Check `klz config export` for the three starter timeout keys before using overrides. Set `KLZ_PNPM_IDLE_TIMEOUT` for visible progress, `KLZ_PNPM_SILENT_TIMEOUT` for transfers with no byte events and `KLZ_PNPM_TOTAL_TIMEOUT` for all preflight attempts. Use positive durations such as `10m` in the process environment. A timeout extension cannot fix authentication, integrity or version errors.
- **Port in use**: pass another `klz dev --api-port` or `dev.apiPort` in `klozon.yaml` and keep the frontend API URL in sync.
- **Remote/manual deployments** — only for a verified fresh database, use the server bootstrap workflow in [release.md](release.md). If a manual token is necessary, the operator must provision it out of band. Never capture token init output in an Agent transcript.


## Unconfigured deployment target

When the CLI reports a missing deploy.envs.prod.mode, inspect the current workspace and distinguish static Pages, Cloudflare with a backend and a host deployment. Blank test/prod entries are intentional. For static sites see [Pages only](release.md#cloudflare-pages-only). Preserve configured targets and never recreate the site or add database credentials just to pass a preview.
