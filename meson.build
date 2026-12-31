# Keep the licence identifiers in sync with the terms in README.md.
project('orchestration', version: '0.12.0', meson_version: '>=1.12.0',
  license: ['GPL-3.0-or-later', 'CC0-1.0'])

source_root = meson.project_source_root()
build_root = meson.project_build_root()
fs = import('fs')
linter = find_program('superloop-lint', required: true)
installer = find_program('superloop-install', required: true)
tools_private_dir = get_option('tools_private_dir')
if tools_private_dir == ''
  tools_private_dir = get_option('prefix') / get_option('libexecdir') / 'superloop'
endif
sync = find_program(tools_private_dir / 'build-sync', required: true)
python3 = find_program('python3', required: true)
git = find_program('git', required: true)

burn_input = get_option('burn_input')
lint_mode_args = []
if burn_input != ''
  lint_mode_args = ['--public-pack', '--burn-input', burn_input]
  message('Lint mode: public-pack (external burn input supplied)')
else
  message('Lint mode: ordinary (no burn input supplied)')
endif
domain = get_option('domain')
release_tag = get_option('release_tag')
release_name = release_tag == '' ? 'unreleased' : release_tag
source_commit = run_command(git, '-C', source_root, 'rev-parse', 'HEAD', check: true).stdout().strip()
# A new commit or checkout changes the recorded source commit, so Git's HEAD and its branch ref reconfigure the build.
source_head = run_command(git, '-C', source_root, 'rev-parse', '--path-format=absolute', '--git-path', 'HEAD', check: true).stdout().strip()
configure_file(input: source_head, output: 'source-head', copy: true)
source_ref = run_command(git, '-C', source_root, 'symbolic-ref', '-q', 'HEAD', check: false)
if source_ref.returncode() == 0
  source_ref_path = run_command(git, '-C', source_root, 'rev-parse', '--path-format=absolute', '--git-path', source_ref.stdout().strip(), check: true).stdout().strip()
  if fs.exists(source_ref_path)
    configure_file(input: source_ref_path, output: 'source-ref', copy: true)
  endif
endif
unreleased = get_option('install_unreleased')
resource_dir = get_option('prefix') / get_option('datadir') / 'orchestration'
payload = release_tag != '' or unreleased
if release_tag != ''
  if unreleased
    error('Choose either release_tag or install_unreleased, not both')
  endif
  if domain != 'server'
    error('release_tag requires domain=server')
  endif
  if release_tag != 'v' + meson.project_version()
    error('release_tag must be v@0@'.format(meson.project_version()))
  endif
  tag_ref = 'refs/tags/' + release_tag + '^{commit}'
  tagged = run_command(git, '-C', source_root, 'rev-parse', '--verify', '--quiet', tag_ref, check: false)
  if tagged.returncode() != 0 or tagged.stdout().strip() != source_commit
    error('release_tag must resolve to the checked-out commit')
  endif
endif
if not payload
  if get_option('licensedir') != ''
    error('licensedir would install depmf.json with the payload disabled. Omit -Dlicensedir for checks only.')
  endif
  message('No files will be installed. Set release_tag for a release or install_unreleased=true for isolated staging.')
endif

# Generated output uses build-sync's non-Cargo version authority.
script_version_roster = {
  'share/orchestration/labels.toml': ['', '0.12.0', 'orchestration'],
}
assert(script_version_roster['share/orchestration/labels.toml'][1] == meson.project_version(), 'labels export version must equal the project version')
labels_program = '{"kind":"program","identity":"share/orchestration/labels.toml","output":"labels.toml","package":"orchestration","form":"shell","version_authority":"meson.build:script_version_roster","version":"@0@","release_group":"orchestration"}'.format(meson.project_version())
labels_ledger = configure_file(input: 'maps/list.in', output: 'dependency-ledger.jsonl', configuration: {'PATHS': labels_program})
record_args = ['--ledger', labels_ledger, '--source-root', source_root, '--source-repository', 'orchestration', '--source-commit', source_commit, '--producer', linter.full_path(), '--domain', domain]

subdir('adr')
subdir('docs/spec')
subdir('docs')

linter_paths = [
  '.linter/environments.toml',
  '.linter/imports/tools.toml',
  '.linter/lists.toml',
  '.linter/owners.toml',
  '.linter/policies.toml',
  '.linter/policy-assembly-publications.toml',
  '.linter/policy-interchange.toml',
  '.linter/policy-legacy-implementation.toml',
  '.linter/policy-legacy-record-references-repository.toml',
  '.linter/policy-legacy-record-references.toml',
  '.linter/policy-legacy-section-references-repository.toml',
  '.linter/policy-legacy-section-references.toml',
  '.linter/policy-legacy-tag-references.toml',
  '.linter/policy-legacy-todos.toml',
  '.linter/policy-legacy-unprefixed-record-references.toml',
  '.linter/policy-owner-names.toml',
  '.linter/policy-public-pack-values.toml',
  '.linter/policy-references-divisions.toml',
  '.linter/policy-references-path-linking.toml',
  '.linter/policy-references-prefix-numbers.toml',
  '.linter/policy-references-scenarios.toml',
  '.linter/policy-spdx.toml',
  '.linter/shape.toml',
  'docs/public/unpublished-labels.toml',
]
root_paths = ['install/probe.py', 'tests/test_install.py', 'install/guide.py', 'install/sources.py', '.gitignore', 'CHANGELOG.md', 'environment/common.md', 'environment/claude.md', 'environment/antigravity.md', 'LICENSE-CODE', 'LICENSE-DOCS', 'ORCHESTRATION.md', 'operations.md', 'README.md', 'CONTRIBUTING.md', 'SECURITY.md', 'public-set.toml', 'tests/test_labels_record.py', 'tests/test_rulebook_render.py']
example_subject_paths = []
example_relative_subjects = []
foreach path : example_names_paths
  if path != 'docs/examples/meson.build' and path != 'docs/examples/meson.options'
    example_subject_paths += path
  endif
endforeach
foreach name : example_names
  if name != 'examples/meson.build' and name != 'examples/meson.options'
    example_relative_subjects += name.replace('examples/', '')
  endif
endforeach
prose_paths = adr_names_paths + spec_names_paths + docs_top_names_paths + coreos_names_paths + reference_names_paths + proposal_names_paths + ['CHANGELOG.md', 'environment/common.md', 'environment/claude.md', 'environment/antigravity.md', 'ORCHESTRATION.md', 'operations.md', 'README.md', 'CONTRIBUTING.md', 'SECURITY.md']
foreach path : example_subject_paths
  if path.endswith('.md')
    prose_paths += path
  endif
endforeach
declared_paths = linter_paths + root_paths + adr_names_paths + spec_names_paths + docs_top_names_paths + coreos_names_paths + reference_names_paths + proposal_names_paths + example_subject_paths + ['docs/spec.md']

# Build definitions are Meson's graph, not linter subjects.
# maps/list.in and maps/empty.in are configuration templates and are excluded from the subject census.
excluded_pattern = '(^|/)meson[.](build|options)$|^maps/(list|empty)[.]in$'
declared_list = configure_file(input: 'maps/list.in', output: 'declared-paths.txt', configuration: {'PATHS': '\n'.join(declared_paths)})
excluded_list = configure_file(input: 'maps/empty.in', output: 'excluded-paths.txt', copy: true)
example_list = configure_file(input: 'maps/list.in', output: 'example-paths.txt', configuration: {'PATHS': '\n'.join(example_relative_subjects)})
example_excluded = configure_file(input: 'maps/empty.in', output: 'example-excluded.txt', copy: true)

check_inputs = []
fmt_inputs = []
project_inputs = []
assembly_inputs = []
export_inputs = []
fmt_args = []
foreach path : declared_paths
  if path != '.gitignore'
    check_inputs += files(path)
  endif
endforeach
foreach path : prose_paths
  fmt_inputs += files(path)
  fmt_args += source_root / path
endforeach
foreach path : linter_paths
  project_inputs += files(path)
  export_inputs += files(path)
endforeach
foreach path : adr_names_paths + spec_names_paths + docs_top_names_paths + coreos_names_paths + reference_names_paths + proposal_names_paths + ['environment/common.md', 'environment/claude.md', 'environment/antigravity.md', 'ORCHESTRATION.md', 'operations.md', 'README.md', 'CONTRIBUTING.md', 'SECURITY.md']
  export_inputs += files(path)
endforeach
foreach path : spec_names_paths + ['docs/spec.md']
  assembly_inputs += files(path)
endforeach

check_stamp = custom_target('linter-check', input: check_inputs, output: ['linter-check.stamp', 'linter-check.json'], command: [linter, 'check'] + lint_mode_args + ['--root', source_root, '--write-report', '@OUTPUT1@', '--write-stamp', '@OUTPUT0@'], build_by_default: true)
fmt_stamp = custom_target('linter-fmt', input: fmt_inputs, output: ['linter-fmt.stamp', 'linter-fmt.json'], command: [linter, 'fmt', '--check', '--write-report', '@OUTPUT1@', '--write-stamp', '@OUTPUT0@'] + fmt_args, build_by_default: true)
project_stamp = custom_target('linter-project', input: project_inputs, output: ['linter-project.stamp', 'linter-project.json'], command: [linter, 'project'] + lint_mode_args + ['--root', source_root, '--write-report', '@OUTPUT1@', '--write-stamp', '@OUTPUT0@'], build_by_default: true)
assembly_stamp = custom_target('spec-assembly', input: assembly_inputs, output: ['spec-assembly.stamp', 'spec-assembly.json'], command: [linter, 'assemble'] + lint_mode_args + ['--root', source_root, '--write-report', '@OUTPUT1@', '--write-stamp', '@OUTPUT0@'], build_by_default: true)
census_stamp = custom_target('census', input: [declared_list, excluded_list], output: ['census.stamp', 'census.json'], command: [linter, 'census'] + lint_mode_args + ['--root', source_root, '--declared', declared_list, '--excluded', excluded_list, '--pattern', excluded_pattern, '--write-report', '@OUTPUT1@', '--write-stamp', '@OUTPUT0@'], build_always_stale: true, build_by_default: true)
labels_export = custom_target('labels-export', input: export_inputs, output: 'labels.toml', command: [linter, 'export'] + lint_mode_args + ['--root', source_root, '--owner', 'ORCHESTRATION', '--out', '@OUTPUT0@'], build_by_default: true,
  install: payload, install_dir: resource_dir, install_mode: 'rw-r--r--')

labels_record = custom_target('labels-record', input: labels_export, output: 'labels.toml.build.json', command: [sync] + record_args + ['--record', '@INPUT@'], depend_files: files('meson.build'), build_by_default: true)

run_target('spec-assemble', command: [linter, 'assemble'] + lint_mode_args + ['--root', source_root, '--write'])
run_target('linter-project-write', command: [linter, 'project'] + lint_mode_args + ['--root', source_root, '--write'])
run_target('linter-fmt-write', command: [linter, 'fmt'] + fmt_args)

test('linter-check', sync, args: ['--probe', check_stamp[0]], depends: check_stamp, suite: 'lint', timeout: 120)
test('linter-fmt', sync, args: ['--probe', fmt_stamp[0]], depends: fmt_stamp, suite: 'lint', timeout: 120)
test('linter-project', sync, args: ['--probe', project_stamp[0]], depends: project_stamp, suite: 'lint', timeout: 120)
test('spec-assembly', sync, args: ['--probe', assembly_stamp[0]], depends: assembly_stamp, suite: 'lint', timeout: 120)

test('labels-record-contract', python3, args: [files('tests/test_labels_record.py'), sync.full_path(), linter.full_path(), source_root, build_root, source_commit, meson.project_version(), domain, payload.to_string(), release_name], depends: labels_record, suite: 'lint', timeout: 120)
test('install-contract', python3, args: ['-B', files('tests/test_install.py'), source_root, build_root, git.full_path(), payload.to_string()],
  suite: 'lint', timeout: 120)

example_root = source_root / 'docs/examples'
test('example-census', linter, args: ['census', '--root', example_root, '--declared', example_list, '--excluded', example_excluded, '--pattern', '^meson[.](build|options)$', '--required', example_root / 'instance-contract.toml'], suite: 'template', timeout: 120)
test('example-check', linter, args: ['check', '--root', example_root], suite: 'template', timeout: 120)
foreach map_name : ['routine-map', 'antigravity-map', 'tools-map', 'install-map']
  stage_root = build_root / 'stage-' + map_name
  map_args = ['--map', example_root / 'rulebooks' / (map_name + '.toml'), '--shape-root', source_root]
  test(map_name + '-first', installer, args: map_args, env: {'DESTDIR': stage_root}, workdir: source_root, suite: 'template', timeout: 120, is_parallel: false, priority: 10)
  test(map_name + '-again', installer, args: map_args, env: {'DESTDIR': stage_root}, workdir: source_root, suite: 'template', timeout: 120, is_parallel: false, priority: 0)
endforeach

# The production renderer checks both the public fixture and an explicitly
# supplied instance, without copying private overlay values into this tree.
test('rulebook-render-bound', python3,
  args: [files('tests/test_rulebook_render.py'), installer.full_path(), source_root, get_option('rulebook_instance_root')],
  suite: 'template', timeout: 120, is_parallel: false)

if not payload
  configure_file(input: 'maps/empty.in', output: 'expected-files.txt', copy: true)
  configure_file(input: 'maps/empty.in', output: 'install-sources.tsv', copy: true)
endif
if payload
  selector = files('install/sources.py')
  selection_args = [selector, source_root, git.full_path(), source_commit]
  selection = run_command(python3, selection_args, check: false)
  if selection.returncode() != 0
    error(selection.stderr().strip())
  endif
  message(selection.stderr().strip())
  inventory = configure_file(input: 'maps/list.in', output: 'install-sources.tsv',
    configuration: {'PATHS': selection.stdout().strip()})
  if unreleased
    warning('A development install without a stage writes directly to the configured prefix. Always supply --destdir with a fresh private absolute stage directory.')
  endif
  selection_args += [inventory, release_name]
  test('install-selection', python3, args: selection_args, suite: 'lint', timeout: 120)
  meson.add_install_script(python3, selection_args, '--after-copy')
  message('Before meson install --no-rebuild, run the following command and discard any failed stage:')
  message('"@0@" "@1@" "@2@" "@3@" @4@ "@5@" "@6@"'.format(
    python3.full_path(), source_root / 'install/sources.py', source_root, git.full_path(),
    source_commit, build_root / 'install-sources.tsv', release_name))
  custom_target('check-install-inputs', output: 'checked-inputs.stamp',
    command: [python3, selection_args], capture: true,
    build_always_stale: true, build_by_default: true)
  subdir('install')
  configure_file(input: 'maps/list.in', output: 'expected-files.txt',
    configuration: {'PATHS': ordered.strip()})
endif
