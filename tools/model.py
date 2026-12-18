"""Stable identifiers, public references and proof graph operations."""
from itertools import product
from pathlib import Path
import re
import secrets
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = dict(T='Theory', Q='Public questions', C='Constructions and counterexamples', A='Applications')
DIRECTORIES = dict(T='theory', Q='public-questions', C='constructions', A='applications')
COMPLETIONS = {
    'Open': 'No answer is given.',
    'Partial': 'Only some cases or parts are settled.',
    'Conditional': 'The question is fully answered under an additional unproved hypothesis.',
    'Complete': 'The question is fully answered, possibly by a counterexample.',
    'Strengthened': 'A strictly stronger result is proved.'
}
UID_LENGTH = 8
CODE = rf'(?!0{{{UID_LENGTH}}})[A-Z0-9]{{{UID_LENGTH}}}'
MODULE = '[TQCA]-' + CODE
TAG = 'R-' + CODE
SLUG = r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*'
ITEM_LENGTH = 2
ITEM = rf'(?!0{{{ITEM_LENGTH}}})[A-Z0-9]{{{ITEM_LENGTH}}}'
DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
UNIT = TAG + r'(?:\.' + ITEM + r')?'
KEY = UNIT + r'(?:\.[a-z]+)?(?::(?!main$)' + SLUG + r')?'
CONTENTS = r'<!-- contents -->.*?<!-- /contents -->'


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


# A conditional or partial answer must not read as an unconditional proof.
FULL_ANSWERS = {'Affirmative': 'Proved', 'Negative': 'Disproved'}


def answer_label(answer):
    state = answer['completion']
    labels = FULL_ANSWERS if state in ('Complete', 'Strengthened') else {}
    return ' · '.join([state, *(labels.get(k, k) for k in answer.get('conclusions', []))])


def summarize_answers(parts):
    """Combine independent questions, not special cases of one assertion."""
    states = {p['completion'] for p in parts}
    require(states and states <= COMPLETIONS.keys(), 'Invalid completion set')
    if states == {'Open'}:
        return dict(completion='Open')
    if states & {'Open', 'Partial'}:
        completion = 'Partial'
    elif 'Conditional' in states:
        completion = 'Conditional'
    elif 'Strengthened' in states:
        completion = 'Strengthened'
    else:
        completion = 'Complete'

    kinds = {k for p in parts for k in p.get('conclusions', [])}
    polar = kinds & {'Affirmative', 'Negative'}
    conclusions = ['Mixed'] if len(polar) == 2 or 'Mixed' in kinds else sorted(polar)
    if 'Descriptive' in kinds:
        conclusions.append('Descriptive')
    return dict(completion=completion, conclusions=conclusions)


def portable_name(name):
    # Windows reserves device names even with an extension. Repository paths
    # use ASCII components; the enclosing checkout may have any Unicode name.
    return (re.fullmatch(r'[A-Za-z0-9_.-]{1,255}', name) is not None
            and not name.endswith('.')
            and not re.fullmatch(r'con|prn|aux|nul|(?:com|lpt)[1-9]', name.split('.')[0].lower()))


def portable_slug(name):
    return re.fullmatch(SLUG, name) is not None and portable_name(name)


def family(key):
    return key.split(':')[0].split('.')[0]


def unit(key):
    return re.sub(r'\.[a-z]+$', '', key.split(':')[0])


class ResultPaths:
    """Resolve IDs from one catalogue's manifests, never from a directory name."""
    def __init__(self):
        self.names = {}
        self.ids = {}
        self._folded = set()

    def register(self, tag, name):
        require(isinstance(tag, str) and re.fullmatch(TAG, tag), 'Invalid result ID in ' + name)
        require(tag not in self.names, 'Duplicate result ID ' + tag)
        require(name.casefold() not in self._folded, 'Duplicate result directory ' + name)
        # A directory can use a descriptive name or a full result ID.
        require(portable_slug(name) or re.fullmatch(TAG, name), 'Invalid result directory ' + name)
        self.names[tag] = name
        self.ids[name] = tag
        self._folded.add(name.casefold())

    def folder(self, key):
        tag, _, item = unit(key).partition('.')
        # Prefix item directories so codes such as CON are portable to Windows.
        return 'math/results/' + self.names[tag] + ('/supporting-results/I-' + item if item else '')

    def claim_link(self, key):
        part = key.split(':')[0].removeprefix(unit(key)).lstrip('.')
        return self.folder(key) + '/README.md' + ('#part-' + part if part else '')

    def proof_link(self, key):
        name = key.partition(':')[2] or 'main'
        return self.claim_link(key).replace('README.md', f'proofs/{name}.md')

    def route_path(self, key):
        return self.folder(key) + '/PROOF-ORDER.md'

    def route_link(self, key):
        return self.route_path(key) + ('' if key == unit(key) else '#' + anchor(key))


def anchor(key):
    # Markdown anchors fold case, but .AB and .ab are distinct objects.
    if unit(key) != family(key):
        key = key.replace('.', '-item-', 1)
    return key.lower().replace('.', '-').replace(':', '-proof-')


def allocate(prefix, used):
    if prefix in (*CATEGORIES, 'R'):
        while True:
            code = ''.join(secrets.choice(DIGITS) for _ in range(UID_LENGTH))
            candidate = prefix + '-' + code
            if code != '0' * UID_LENGTH and candidate not in used:
                return candidate
    require(re.fullmatch(TAG, prefix), 'Unknown prefix')
    stem = prefix + '.'
    for _ in range(16):
        code = ''.join(secrets.choice(DIGITS) for _ in range(ITEM_LENGTH))
        if code != '0' * ITEM_LENGTH and stem + code not in used:
            return stem + code
    # Avoid unbounded retries if an owner's small namespace is nearly full.
    codes = product(DIGITS, repeat=ITEM_LENGTH)
    next(codes)  # Reserve the all-zero code.
    free = [candidate for digits in codes if (candidate := stem + ''.join(digits)) not in used]
    require(free, 'Namespace exhausted: ' + prefix)
    return secrets.choice(free)


def fields(text):
    rows = re.findall(r'^\*\*([A-Za-z]+)\*\*(.*?)(?=^\*\*[A-Za-z]+\*\*|\Z)', text, re.S | re.M)
    require(len(dict(rows)) == len(rows), 'Duplicate field')
    return {k: v.strip() for k, v in rows}


def parse_refs(text):
    refs = []
    for line in text.splitlines():
        m = re.fullmatch(r'- (?:\[([^\]]+)\] )?\[([^\]]+)\]\((https://[^ )]+)\)\s*(.+)', line)
        require(m, 'Invalid reference ' + line)
        role, label, url, use = m.groups()
        roles = (role or 'Result').split(' + ')
        require(len(roles) == len(set(roles)) and set(roles) <= {'Question','Comparison','Method','Result'},
                'Invalid reference role: ' + str(role))
        require(use.removeprefix('—').strip(), 'Missing reference use: ' + label)
        host = urlsplit(url).hostname or ''
        require('.' in host and not re.fullmatch(r'[.0-9]+',host) and not host.endswith(('.local','.internal')), 'Public source URL required')
        refs.append(dict(label=label, url=url, use=use.removeprefix('— '), role=role or 'Result'))
    return refs


def order(nodes, goal, accepted=()):
    """Postorder of the exact conjunction of inputs, stopping at accepted results."""
    seen, active, cuts, steps = set(), [], [], []
    known = set(accepted)
    for k in accepted:
        require(k in nodes, 'Unknown accepted result ' + k)
        if nodes[k]['kind'] == 'group':
            known.update(e['id'] for e in nodes[k]['needs'])

    def visit(k):
        require(k in nodes, 'Missing node ' + k)
        require(k not in active, 'Cycle ' + ' -> '.join(active+[k]))
        if k in seen:
            return
        seen.add(k)
        if k in known:
            cuts.append(k)
            return
        active.append(k)
        for e in nodes[k]['needs']:
            visit(e['id'])
        active.pop()
        if nodes[k]['kind'] != 'group':
            steps.append(k)

    visit(goal)
    return steps, cuts, seen


def verify_graph(nodes):
    for k, n in nodes.items():
        require(re.fullmatch(KEY, k), 'Invalid ID ' + k)
        for e in n['needs']:
            p = e['id']
            require(p in nodes, k + ' needs ' + p)
        seen = order(nodes, k)[2]
        for dep in seen - {k}:
            require(k.split(':')[0] != dep.split(':')[0],
                    'Proof relies on its own claim: ' + k + ' via ' + dep)
