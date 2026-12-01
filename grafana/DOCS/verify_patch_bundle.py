#!/usr/bin/env python3
"""Apply the external spec patch and source patches to a fresh temporary tree.

Requires Python 3, tar, patch; does not require rpmbuild or download anything.
This verifies patch application only, not a binary build or SAST rescan.
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='New directory for extracted files and log')
    args = parser.parse_args()
    bundle = Path(__file__).resolve().parent.parent
    work = args.output.resolve() if args.output else Path(tempfile.mkdtemp(prefix='grafana-verify-'))
    if args.output:
        work.mkdir(parents=True, exist_ok=False)
    records = []

    def run(command, cwd=work):
        result = subprocess.run(command, cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        records.append({'command': command, 'returncode': result.returncode, 'output': result.stdout})
        (work / 'patch-verification.json').write_text(json.dumps(records, indent=2))
        if result.returncode:
            raise RuntimeError(result.stdout)
        return result.stdout

    shutil.copy2(bundle / 'SPECS/grafana.spec', work / 'grafana.spec')
    run(['patch', '--batch', '--fuzz=0', '-p1', '-i', str(bundle / 'PATCH/grafana.spec.patch')])
    spec = (work / 'grafana.spec').read_text()
    declarations = dict(re.findall(r'^Patch(\d+):\s*(\S+)', spec, re.M))
    order = re.findall(r'^%patch -P (\d+) -p1', spec, re.M)
    assert len(order) == len(set(order)) == len(declarations), 'Duplicate or unapplied patch declaration'
    declared_local = {name + '.new' for name in declarations.values()}
    local_patches = {path.name for path in (bundle / 'PATCH').glob('*.patch.new')}
    assert local_patches <= declared_local, f'Undeclared local patches: {sorted(local_patches - declared_local)}'
    for archive in ('grafana-10.2.6.tar.gz', 'grafana-vendor-10.2.6-23.tar.xz', 'grafana-webpack-10.2.6-23.tar.gz'):
        run(['tar', '-xf', str(bundle / 'SOURCES' / archive)])
    source = work / 'grafana-10.2.6'
    for number in order:
        name = declarations[number]
        local = bundle / 'PATCH' / (name + '.new')
        patch = local if local.is_file() else bundle / 'SOURCES' / name
        assert patch.is_file(), f'Missing patch {name}'
        command = ['patch', '--batch', '--fuzz=0', '-p1', '-i', str(patch)]
        # Spec applies this unchanged vendor patch only on s390x/i686/armv7hl.
        # Validate it without changing the ordinary host source tree.
        if number == '1003':
            command.insert(1, '--dry-run')
        run(command, source)
    rejects = list(source.rglob('*.rej'))
    assert not rejects, f'Unexpected rejects: {rejects}'
    print(f'Validated spec and {len(order)} source patch entries; tree: {source}')
    print(f'Log: {work / "patch-verification.json"}')


if __name__ == '__main__':
    main()
