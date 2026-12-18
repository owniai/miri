"""Build the miri catalogue or inspect an exact proof. Python 3.10+, standard library only."""
import argparse
import json
import re
import subprocess
import sys

from catalogue import Catalogue
from merge_ids import check_merge, registrations, sources
from model import CATEGORIES, ROOT, TAG, allocate, family, order, portable_name, portable_slug, require


def next_item(c, tag):
    require(tag in c.manifests, 'Specify a result ID')
    return allocate(tag, set(c.supporting_results[tag]))


def scaffold(c, action, key, name=None, *, directory=None):
    """Drafts cannot serve as premises until the author removes the warning."""
    if action == 'result':
        require(key in c.pages, 'Specify an existing topic ID')
        require(isinstance(directory, str) and portable_slug(directory)
                and not re.fullmatch(TAG, directory.upper()),
                'Specify a descriptive --folder name such as example-result, not an ID')
        tag = allocate('R', c.nodes)
        c.paths.register(tag, directory)
        meta = spec = dict(id=tag, module=key, proofs={})
    else:
        require(key in c.proofs, 'Unknown result ' + key)
        tag = next_item(c, key) if action == 'supporting-result' else key
        meta = c.manifests[family(tag)]
        if action == 'supporting-result':
            spec = dict(proofs={})
            meta.setdefault('supporting_results', {})[tag.split('.')[1]] = spec
        else:
            spec = meta if key == family(key) else meta['supporting_results'][key.split('.')[1]]
    if action == 'proof':
        require(name and portable_slug(name) and portable_name(name+'.md') and name not in spec['proofs'], 'Invalid or used proof name')
    else:
        name = 'main'
    path = c.root/c.paths.folder(tag)
    proof = path/'proofs'/(name+'.md')
    require(not proof.exists() and (action == 'proof' or not path.exists()), 'Refusing to overwrite a draft')
    parts = spec['proofs'].get('main', {}).get('parts', {})
    spec['proofs'][name] = {'parts': {k: [] for k in parts}} if parts else {'inputs': []}
    proof.parent.mkdir(parents=True, exist_ok=True)
    nav = '<!-- navigation -->\n<!-- /navigation -->'
    inputs = '<!-- inputs -->\n<!-- /inputs -->'
    if action != 'proof':
        (path/'README.md').write_text(f'# Title `{tag}`\n\n{nav}\n\n**Claim**\n\n<!-- proofs -->\n<!-- /proofs -->\n', encoding='utf-8', newline='\n')
    proof_id = tag if name == 'main' else tag+':'+name
    text = f'# Proof `{proof_id}`\n\n{nav}\n\n**Warning** Do not cite. Incomplete proof.\n\n{inputs}\n\n**Argument**\n'
    for letter in parts:
        text += f'\n## Part {letter}\n\n{inputs}\n\n**Argument**\n'
    proof.write_text(text, encoding='utf-8', newline='\n')
    (c.root/c.paths.folder(family(tag))/'result.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
    print('Complete', proof.relative_to(c.root), 'and its statement before sync.')


def changes(c, base):
    """Protect registered IDs even if the base has no generated reader data."""
    registered = registrations(sources(c.root, base))
    missing = registered.keys() - c.pages.keys() - c.proofs.keys()
    require(not missing, 'Keep established IDs: ' + ', '.join(sorted(missing)))
    path = 'reader/assets/data.js'
    if not subprocess.check_output(['git', 'ls-tree', base, '--', path], cwd=c.root):
        return
    previous = subprocess.check_output(['git', 'show', base+':'+path], cwd=c.root, encoding='utf-8')
    graph = json.loads(previous.removeprefix('const db = ').strip().removesuffix(';'))
    old = graph['nodes']
    def subquestions(questions):
        return {part['id'] for q in questions.values() for part in q.get('parts', [])}
    lost = subquestions(graph.get('questions', {})) - subquestions(c.questions)
    require(not lost, 'Keep subquestion IDs: ' + ', '.join(sorted(lost)))
    removed = set(old)-set(c.nodes)
    require(not removed, 'Keep IDs and mark withdrawn proofs: ' + ', '.join(sorted(removed)))
    for k, node in old.items():
        fields = (node.keys() | c.nodes[k].keys()) - {'users', 'link', 'statement'}
        if any(node.get(f) != c.nodes[k].get(f) for f in fields):
            print('Affected proofs:', k, '->', ', '.join(c.impact(k)) or 'none')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest='action', required=True)
    actions.add_parser('sync')
    check = actions.add_parser('check')
    check.add_argument('--strict', action='store_true')
    mode = check.add_mutually_exclusive_group()
    mode.add_argument('--base')
    mode.add_argument('--merge', nargs=2, metavar=('TARGET', 'INCOMING'),
                      help='only compare independent ID assignments in two commits before merging')
    actions.add_parser('export')
    preview = actions.add_parser('next-id', help='preview candidate IDs without reserving them',
                                 description='Preview candidate IDs without reserving them.')
    preview.add_argument('key', nargs='?', metavar='RESULT_ID',
                         help='preview a supporting result ID under this result instead')
    for action in ('result', 'supporting-result', 'proof', 'proof-order', 'impact'):
        cmd = actions.add_parser(action)
        cmd.add_argument('key')
        if action == 'result':
            cmd.add_argument('--folder', required=True, dest='directory', metavar='NAME',
                             help='descriptive lowercase directory name, e.g. example-result')
        if action == 'proof':
            cmd.add_argument('name')
        if action in ('proof-order', 'impact'):
            cmd.add_argument('--json', action='store_true')
        if action == 'proof-order':
            cmd.add_argument('--known', nargs='+', action='extend', default=[])
            cmd.add_argument('--strict', action='store_true')
    args = parser.parse_args()
    if args.action == 'check' and args.merge:
        if args.strict:
            parser.error('Use --strict on the combined catalogue, not with --merge')
        check_merge(ROOT, *args.merge)
        print('No independently added IDs collide. Check the combined catalogue separately.')
        return
    c = Catalogue(starting_topic=args.key if args.action == 'result' else None)
    if args.action == 'next-id':
        if args.key:
            print(next_item(c, args.key))
        else:
            for code in [*CATEGORIES, 'R']:
                print(allocate(code, set(c.nodes)|set(c.pages)))
    elif args.action in ('result', 'supporting-result', 'proof'):
        scaffold(c, args.action, args.key, getattr(args, 'name', None), directory=getattr(args, 'directory', None))
    elif args.action == 'export':
        print(json.dumps(c.graph(), ensure_ascii=False, indent=2))
    elif args.action in ('check','sync'):
        c.sync(write=args.action == 'sync')
        count = c.check_files()
        if args.action == 'check':
            if args.base:
                changes(c, args.base)
            if args.strict:
                require(not any(c.cautions(k) for k in c.nodes), 'Scope limitations or suspended citations')
        print(f'{len(c.pages)} topics, {len(c.listed_results)} results, {len(c.auxiliary)} auxiliary, {len(c.nodes)} nodes, {count} local links checked.')
    else:
        key = args.key
        require(key in c.nodes, 'Unknown ID ' + key)
        if args.action == 'proof-order':
            steps, cuts, _ = order(c.nodes, key, args.known)
            warnings = c.cautions(key)
            data = dict(steps=steps, accepted=cuts, cautions=warnings)
            if warnings and not args.json:
                for k in warnings:
                    n = c.nodes[k]
                    print(k, n['warning'] or n['scope'])
            reject = (args.strict and warnings) or any(c.nodes[k]['stopped'] for k in warnings)
        else:
            # Editing a statement affects every proof of that statement.
            choices = [key] if ':' in key else [k for k,n in c.nodes.items() if n['claimId'] == key]
            affected = {p for choice in choices for p in c.impact(choice)}
            steps = data = sorted(affected)
            reject = False
        if args.json:
            print(json.dumps(data))
        else:
            for i, step in enumerate(steps, 1):
                print(i, step, c.nodes[step]['title'])
        require(not reject, 'Proof route has a scope limitation or suspended citation')


if __name__ == '__main__':
    # A pipe or redirected file need not use the console's Unicode encoding.
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    sys.stderr.reconfigure(encoding='utf-8', errors='backslashreplace')
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
