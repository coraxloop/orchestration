custom_target('reading-pages', output: 'INDEX.md',
  command: page_command + ['--directory', doc_dir, '--output', meson.current_build_dir() / 'INDEX.md'] + page_identity,
  build_always_stale: true, build_by_default: true, install: true,
  install_dir: doc_dir, install_mode: 'rw-r--r--')
destinations += doc_dir / 'INDEX.md'
