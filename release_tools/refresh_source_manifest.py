#!/usr/bin/env python3
"""Refresh source checksums after a reviewed edit; never accept changed frozen inputs.

The original archive is the historical reference. These manifests describe the
current source candidate. Rebuilding its image is a separate required step.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def refresh(root, *, write=False):
    baseline = json.loads((root / 'experiments/release_invariants.json').read_text())
    for name, spec in baseline['frozen_inputs'].items():
        expected = spec if isinstance(spec, str) else spec['sha256']
        path = root / name
        if not path.is_file() or digest(path) != expected:
            raise ValueError('Frozen scientific input changed; do not refresh its checksum: ' + name)
    changed = []
    for name in ('release/scientific-files.sha256', 'release/scientific-reference.sha256'):
        path = root / name
        entries = dict((row.split('  ', 1)[1], row.split('  ', 1)[0])
                       for row in path.read_text().splitlines())
        if name == 'release/scientific-files.sha256':
            for relative in ('release_tools/refresh_source_manifest.py',
                             'release_tools/verify_distribution.py',
                             'tests/unit/test_review_fixes.py', 'release/scoring-correction.json'):
                entries.setdefault(relative, '')
        updated = {}
        for relative, previous in sorted(entries.items()):
            candidate = root / relative
            if not candidate.resolve().is_relative_to(root.resolve()):
                raise ValueError('Unsafe manifest path: ' + relative)
            updated[relative] = digest(candidate)
            if previous != updated[relative]:
                changed.append(name + ': ' + relative)
        if write:
            path.write_text(''.join(value + '  ' + key + '\n' for key, value in updated.items()))
    return changed


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write refreshed source manifests after review')
    args = parser.parse_args()
    changed = refresh(ROOT, write=args.write)
    print(('Updated' if args.write else 'Would update') + ' source entries: ' + str(len(changed)))
    print('Frozen scientific inputs verified. Rebuild edited images with AE_IMAGE_SOURCE=build ./ae.sh quickstart.')
    if changed and not args.write:
        raise SystemExit(1)
