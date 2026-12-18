# Offline npm downloads for the Booster T2 dashboard

The [npm download list](npm_offline_packages.tsv) contains all 78 tarball URLs
from the dashboard's [package-lock.json](../dashboard/frontend/package-lock.json),
with their exact versions and integrity hashes. The two Ubuntu columns mark
packages whose platform constraints allow that target. Each column has 53
eligible entries including optional dependencies. npm selects the required
subset for the actual target.

Use **Node.js 22.12 or newer within the 22.x release line**. The current WSL
workflow uses Node 22.22.0 and npm 11.11.0. To install Node offline, bring the
matching Linux Node archive, which includes npm, and its checksum manifest.
Use `node-v22.22.0-linux-x64.tar.xz` for Intel/AMD Ubuntu WSL or
`node-v22.22.0-linux-arm64.tar.xz` for Jetson. Verify the chosen archive
against `SHASUMS256.txt`. [Node.js 22.22.0 downloads](https://nodejs.org/dist/v22.22.0/)

## 1. Extract the tarball URLs for your target

Run from the project checkout. Use column 5 for Ubuntu AMD64 or column 6
for Ubuntu ARM64. The TSV is also usable directly in a spreadsheet or an
offline-transfer inventory.

```bash
cd "$HOME/booster_t2_merged/Booster_T2"
awk -F '\t' 'NR > 1 && $5 == "yes" {print $3}' docs/npm_offline_packages.tsv
awk -F '\t' 'NR > 1 && $6 == "yes" {print $3}' docs/npm_offline_packages.tsv
```

For a rebuild, bring the npm cache populated using the procedure below.
The URL list records the package files for transfer and review. A directory
of downloaded tarballs does not by itself populate npm's cache.

## 2. Prepare and verify a cache on staging

Use a connected staging environment with the same Linux architecture as
the offline build target. Create a separate cache for each architecture.
For example, use `t2-npm-cache-amd64` on x86-64 WSL and
`t2-npm-cache-arm64` on Jetson. Keep optional and development packages
enabled because the frontend build requires them.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard/frontend"
T2_NPM_CACHE="$HOME/t2-npm-cache-$(dpkg --print-architecture)"
npm ci --cache "$T2_NPM_CACHE" --include=dev --include=optional --no-audit --no-fund

npm ci --offline --cache "$T2_NPM_CACHE" --include=dev --include=optional --no-audit --no-fund
npm run build
```

The second install checks the cache with npm network access disabled.
Transfer the entire cache directory, including its `_cacache` subdirectory,
and the same dashboard source and lockfile. Use the same Node and npm
versions where possible. Repeat this process if the lockfile changes.
[npm ci reference](https://docs.npmjs.com/cli/v11/commands/npm-ci/)

## 3. Install and build in the lab

Use the staged Node and npm on your PATH. Run these commands with the
transferred cache at the path shown or update `T2_NPM_CACHE` to its location.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard/frontend"
T2_NPM_CACHE="$HOME/t2-npm-cache-$(dpkg --print-architecture)"
npm ci --offline --cache "$T2_NPM_CACHE" --include=dev --include=optional --no-audit --no-fund
npm run build
test -s dist/index.html
```

If npm reports a missing cached package, update and recheck the cache on
staging using the same lockfile and target. If the error names Rolldown or
Lightning CSS and occurs only on Jetson, check that the cache includes the
`linux-arm64-gnu` bindings.

## 4. Use a prebuilt dashboard instead

If you only need to run the dashboard, transfer the entire
`dashboard/frontend/dist/` from a matching source checkout and start
with `DASHBOARD_USE_PREBUILT=1`. That path needs neither Node.js nor npm
packages in the lab. The Jetson Dockerfile uses this prebuilt path.
[Docker build guide](docker_build.md#build-the-dashboard-frontend)
