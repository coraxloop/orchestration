## Instance profile · `sec:environment:instance-profile`

### Build toolbox profile · `sec:environment:build-toolbox-profile`

Reading order and parent: (`guide:examples:rulebooks`).

**Listing (Build-toolbox recipe)** · `listing:environment:build-toolbox-recipe`

The fictional build box is `sagofink-build`. If the checkout has no lock, resolve the dependencies before this build, because `--locked` refuses to run without one. Its recipe pins `PATH` and keeps the cargo home, free of credentials and lasting settings, and one target directory per purpose below `/srv/example/example-user/.cache/build-box/`:

```bash
example-host-run sagofink-build sh -c 'export PATH=/usr/bin:/bin TMPDIR=/srv/example/example-user/.cache/tmp CARGO_HOME=/srv/example/example-user/.cache/build-box/cargo CARGO_TARGET_DIR=/srv/example/example-user/.cache/build-box/<purpose>; cd <checkout> && example-low-priority cargo build -p <package> --release --locked'
```

### Temporary storage profile · `sec:environment:temporary-storage-profile`

**Setting (Temporary root)** · `setup:environment:temporary-root`

`TMPDIR` is `/srv/example/example-user/.cache/tmp`, disk-backed with ample free space, and is exported inside every container command and every stdin-fed script; the fictional `/tmp` is memory-backed and never holds a build or a large file.
