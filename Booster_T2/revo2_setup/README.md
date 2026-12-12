# BrainCo Revo2 setup

- `01_online` holds the original downloads and upstream Git checkouts.
- `02_offline` links to the verified sources, Debian packages, and Python
  wheels in [the project SDK directory](../sdk/brainco_revo2/README.md).
  The Debian packages are split into `amd64` and `arm64`.
- `03_validation` holds the local download environment, validation script,
  and historical reports. The reports retain the paths used when they ran.

Run the path and package checks from the repository root.

```bash
bash Booster_T2/revo2_setup/03_validation/scripts/check_layout.sh
```

The offline links are relative to this checkout. To transfer the offline
bundle on its own, copy it with symlinks dereferenced.
