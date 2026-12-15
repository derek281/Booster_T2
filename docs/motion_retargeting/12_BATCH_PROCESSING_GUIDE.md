# Batch processing

Pass one .bvh or a dataset root and a T2 MuJoCo XML. Select upper, lower or whole. Filter with --subject or --category, choose optional approximate --rate, or use --force to recompute. The output lock serializes writers. Every discovered file has a manifest row. Invalid parse, unsupported retarget, failed export and successful preview are distinct. Re-running verifies checksums before skipping a completed artifact. Failed entries are retried; filters leave unprocessed entries pending.
