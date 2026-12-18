"""Compare independently assigned IDs in Git trees without checking out either branch."""
from collections import defaultdict
from io import BytesIO
import json
import re
import subprocess

from catalogue import read_heading, unique_object
from model import DIRECTORIES, ITEM, MODULE, TAG, allocate, family, require, unit


def full_hash(revision):
    require(re.fullmatch(r'[0-9a-f]{40}(?:[0-9a-f]{24})?', revision), 'Expected a full commit hash')
    return revision


def sources(root, revision):
    """Read just topic pages and manifests, not generated indexes or code from a branch."""
    listing = subprocess.check_output(['git', 'ls-tree', '-rz', full_hash(revision), '--', 'math'], cwd=root)
    files = []
    for entry in listing.split(b'\0'):
        if not entry:
            continue
        info, raw = entry.split(b'\t', 1)
        path = raw.decode('utf-8')
        parts = path.split('/')
        topic = len(parts) == 3 and parts[1] in DIRECTORIES.values() and path.endswith('.md')
        result = len(parts) == 4 and parts[1] == 'results' and parts[-1] == 'result.json'
        if topic or result:
            mode, kind, oid = info.split()
            require(mode in (b'100644', b'100755') and kind == b'blob', 'Invalid registration: ' + path)
            files.append((path, oid))
    # Batch by object ID: paths are never interpreted as Git revisions or commands.
    blobs = BytesIO(subprocess.check_output(['git', 'cat-file', '--batch'], cwd=root,
                                           input=b''.join(oid+b'\n' for _, oid in files)))
    for path, oid in files:
        header = blobs.readline().split()
        require(len(header) == 3 and header[:2] == [oid, b'blob'], 'Missing registration: ' + path)
        data = blobs.read(int(header[2]))
        require(blobs.read(1) == b'\n', 'Incomplete registration: ' + path)
        yield path, data.decode('utf-8')


def registrations(files, users=None):
    """Map each random ID to its declaration; track only direct incoming references."""
    ids = {}

    def register(key, path):
        require(key not in ids, 'Duplicate ID ' + key + ': ' + ids.get(key, '') + ' and ' + path)
        ids[key] = path

    for path, text in files:
        if path.endswith('.md'):
            _, key = read_heading(text.partition('\n')[0], MODULE, 'Invalid topic heading ' + path)
            register(key, path)
            continue
        data = json.loads(text, object_pairs_hook=unique_object)
        tag = data['id']
        require(re.fullmatch(TAG, tag), 'Invalid result ID: ' + path)
        register(tag, path)
        specs = {tag: data}
        for code, item in data.get('supporting_results', {}).items():
            require(re.fullmatch(ITEM, code), 'Invalid supporting result: ' + path)
            register(tag+'.'+code, path)
            specs[tag+'.'+code] = item
        if users is None:
            continue
        for topic in [data['module'], *data.get('also_answers', [])]:
            users[topic].add(tag)
        for owner, spec in specs.items():
            for name, proof in spec['proofs'].items():
                suffix = '' if name == 'main' else ':'+name
                parts = proof['parts'] if 'parts' in proof else {'': proof['inputs']}
                for letter, inputs in parts.items():
                    referrer = owner + ('.'+letter if letter else '') + suffix
                    for edge in inputs:
                        target = edge['id']
                        for key in {family(target), unit(target)}:
                            users[key].add(referrer + ' uses ' + target)
    return ids


def common_bases(root, target, incoming):
    result = subprocess.run(['git', 'merge-base', '--all', full_hash(target), full_hash(incoming)],
                            cwd=root, encoding='utf-8', stdout=subprocess.PIPE)
    require(result.returncode == 0 and result.stdout.strip(),
            'Cannot compare IDs without a common ancestor. Check both hashes and the available history.')
    return result.stdout.splitlines()


def check_merge(root, target, incoming):
    """A textual merge can hide a duplicate. Compare the original tips instead."""
    shared = set()
    for base in common_bases(root, target, incoming):
        shared.update(registrations(sources(root, base)))
    kept = registrations(sources(root, target))
    users = defaultdict(set)
    draft = registrations(sources(root, incoming), users)
    collisions = (kept.keys() & draft.keys()) - shared
    if not collisions:
        return
    used = shared | kept.keys() | draft.keys()
    lines = ['Independently added IDs. Keep the target IDs. Check whether the additions are distinct.']
    for key in sorted(collisions):
        # A new owner takes its entire namespace with it, including local suffixes.
        if family(key) != key and family(key) in collisions:
            continue
        prefix = family(key) if '.' in key else key[0]
        lines.extend([key, '  Target: ' + kept[key], '  Incoming: ' + draft[key]])
        try:
            candidate = allocate(prefix, used)
        except ValueError as exc:
            lines.append('  ' + str(exc))
        else:
            used.add(candidate)
            lines.append('  Candidate for a distinct incoming draft: ' + candidate)
        for ref in sorted(users[key]):
            lines.append('  Incoming reference: ' + ref)
    lines.append('Review headings, links and hand-written citations on the incoming branch only. No files changed.')
    raise ValueError('\n'.join(lines))
