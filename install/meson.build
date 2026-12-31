prefix = get_option('prefix')
doc_dir = get_option('docdir')
if doc_dir == ''
  doc_dir = get_option('datadir') / 'doc' / 'orchestration'
endif
doc_dir = prefix / doc_dir
license_dir = doc_dir
destinations = [resource_dir / 'labels.toml']
if get_option('licensedir') != ''
  license_dir = prefix / get_option('licensedir')
  # Meson itself installs the dependency manifest on an unfiltered install.
  destinations += license_dir / 'depmf.json'
endif

foreach directory : [resource_dir, doc_dir, license_dir]
  if '//' in directory or directory.endswith('/') or '..' in directory.split('/') or '.' in directory.split('/') or '~' in directory or '\n' in directory or '\r' in directory
    error('Unsafe install directory: ' + directory)
  endif
  if directory == '/' or directory == build_root or directory.startswith(build_root + '/') or directory == source_root or directory.startswith(source_root + '/')
    error('Choose an install directory outside the build tree and source tree: ' + directory)
  endif
endforeach
if resource_dir == doc_dir or resource_dir.startswith(doc_dir + '/') or doc_dir.startswith(resource_dir + '/')
  error('Resource and documentation directories must be disjoint')
endif

message('Resources: ' + resource_dir)
message('Reading: ' + doc_dir + (get_option('install_docs') ? '' : ' (disabled)'))
message('Licences: ' + license_dir)
paths = run_command(
  python3, files('sources.py'), '--destinations', resource_dir, doc_dir, license_dir,
  check: true,
).stdout().strip().split('\n')
default_resources = paths[0] == 'default'
if unreleased and paths.length() > 1
  error('Development installation targets a live home directory: ' + paths[1] + '. Choose disposable destinations.')
endif
if not default_resources
  message('This resource directory differs from the rulebook default. Register it in the instance profile and the orchestrator document register.')
endif

probe = run_command(python3, files('probe.py'), installer.full_path(), build_root, check: false)
message(probe.stdout().strip())
if probe.returncode() != 0
  error(probe.stderr().strip())
endif

copies = {}
foreach row : selection.stdout().strip().split('\n')
  fields = row.split('\t')
  role = fields[0]
  path = fields[1]
  if role == 'commit' or role.startswith('exclude:')
    continue
  endif
  original = files('../' + path)[0]
  if role == 'resource'
    relative = fields[2]
    # Keep both uses of one source visible to the page writer.
    name = 'resource-' + relative.replace('/', '-')
    if name in copies
      error('Resource copy collision: ' + relative + ' and ' + copies[name])
    endif
    copies += {name: relative}
    copy = configure_file(input: original, output: name, copy: true)
    resource_parent = '/' in relative ? resource_dir / fs.parent(relative) : resource_dir
    install_data(copy, rename: fs.name(relative), install_dir: resource_parent,
      install_mode: 'rw-r--r--')
    destinations += resource_dir / relative
  endif
  if role == 'licence'
    install_data(original, install_dir: license_dir, install_mode: 'rw-r--r--')
    destinations += license_dir / path
  elif get_option('install_docs')
    reading_parent = '/' in path ? doc_dir / fs.parent(path) : doc_dir
    install_data(original, install_dir: reading_parent, install_mode: 'rw-r--r--')
    destinations += doc_dir / path
  endif
endforeach

guide = custom_target('resource-guide', output: 'README.md',
  input: [inventory, labels_export, labels_record],
  command: [python3, files('guide.py'), '@INPUT@', '@OUTPUT@', source_commit,
            meson.project_version(), domain, release_name],
  build_by_default: true, install: true, install_dir: resource_dir, install_mode: 'rw-r--r--')
destinations += resource_dir / 'README.md'

# The page writer trusts the supplied checkout identity. Verify it immediately
# before each invocation, even after a build of unchanged inputs.
page_command = [python3, selection_args, '--pages',
  installer.full_path(), 'pages', '--installed', build_root / 'meson-info/intro-installed.json',
  '--source-root', source_root, '--build-root', build_root]
page_identity = ['--repository', 'orchestration', '--release', release_name, '--commit', source_commit, '--state', 'clean']
custom_target('resource-pages', output: 'INDEX.md', depends: [guide, labels_export],
  command: page_command + ['--directory', resource_dir, '--output', meson.current_build_dir() / 'INDEX.md'] + page_identity,
  build_always_stale: true, build_by_default: true, install: true,
  install_dir: resource_dir, install_mode: 'rw-r--r--')
destinations += resource_dir / 'INDEX.md'
if get_option('install_docs')
  subdir('reading')
endif

# Sort the declarations independently of both introspection and staged files.
declared = configure_file(input: '../maps/list.in', output: 'destinations.txt',
  configuration: {'PATHS': '\n'.join(destinations)})
order = find_program('sort')
ordered = run_command(order, declared, env: {'LC_ALL': 'C'}, check: true).stdout()
seen = {}
foreach destination : destinations
  if destination in seen
    error('Duplicate install destination: ' + destination)
  endif
  seen += {destination: true}
endforeach
