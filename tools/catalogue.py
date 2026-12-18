"""Load one mathematical record per directory. Never read generated indexes as input."""
from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
from heapq import heappop, heappush
from pathlib import Path
import json
import re

from checks import check_files
from msc import FIELD, labels_for, read_codes
from model import (CATEGORIES, COMPLETIONS, CONTENTS, DIRECTORIES, FULL_ANSWERS, KEY, MODULE, ROOT,
                   ITEM, ResultPaths, answer_label, family, fields, order, parse_refs, portable_name, portable_slug,
                   unit, require, summarize_answers, verify_graph)

NAV = r'<!-- navigation -->.*?<!-- /navigation -->'
INPUTS = r'<!-- inputs -->.*?<!-- /inputs -->'


def read_heading(line, identifier, error):
    """Read the title and its trailing ID badge, not an ID from the title text."""
    match = re.fullmatch(r'# (\S(?:.*\S)?) `(' + identifier + r')`', line)
    require(match, error)
    return match.groups()


def unique_object(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'Duplicate JSON key')
    return obj


def parse_inputs(rows):
    require(isinstance(rows, list), 'Inputs must be a list')
    ids = set()
    for edge in rows:
        require(isinstance(edge, dict) and set(edge) == {'id', 'use'}, 'Expected id and use')
        key, use = edge['id'], edge['use']
        require(isinstance(key, str) and re.fullmatch(KEY, key), 'Invalid input ID')
        require(key not in ids, 'Duplicate input ' + key)
        require(isinstance(use, str) and use.strip() and '\n' not in use, 'Missing use of ' + key)
        ids.add(key)
    return rows


def read_answer(key, text, paths, *, aggregate=False, part=False):
    labels = re.findall(r'^\*\*Completion\*\*(.*)$', text, re.M)
    questions = re.findall(r'^\*\*Question\*\* (.+)$', text, re.M)
    answers = re.findall(r'^\*\*Answer and scope\*\* (.*)$', text, re.M)
    require(len(questions) == len(answers) == 1, 'Incomplete question ' + key)
    # Markdown links at the end of the answer are navigation, not mathematical prose.
    links = re.search(r'(?:\[[^\]]+\]\(\.\./results/[^)]+\)(?: · )?)+\.?$', answers[0])
    scope = answers[0][:links.start()].strip() if links else answers[0].strip()
    require(scope, 'Missing answer and scope ' + key)
    answer = dict(text=questions[0])
    if not part:
        sources = re.findall(r'^\*\*Source\*\* (.+)$', text, re.M)
        require(len(sources) == 1, 'Incomplete question ' + key)
        answer['source'] = parse_refs('- [Question] ' + sources[0])[0]
    if aggregate:
        require(not labels, 'Duplicate completion ' + key)
        answer['scope'] = scope
        return answer
    require(len(labels) == 1, 'Invalid or missing completion ' + key)
    state, *kinds = labels[0].strip().split(' · ')
    require(state in COMPLETIONS, 'Invalid or missing completion ' + key)
    answer.update(completion=state, scope=scope)
    require(state == 'Open' or kinds, 'Missing conclusion ' + key)
    if kinds:
        names = {v: k for k, v in FULL_ANSWERS.items()} if state in ('Complete', 'Strengthened') else {}
        kinds = [names.get(k, k) for k in kinds]
        require(state != 'Open' and len(kinds) == 1 and kinds[0] in ('Affirmative', 'Negative', 'Mixed', 'Descriptive'),
                'Invalid conclusion ' + key)
        answer['conclusions'] = kinds
    if part:
        answer['id'] = key
        targets = re.findall(r'\]\(\.\./results/([^)]+)\)', links[0]) if links else []
        results = []
        for target in targets:
            match = re.fullmatch(r'([^/]+)/README\.md(?:#part-([a-z]+))?', target)
            require(match and match[1] in paths.ids, 'Invalid result link ' + key)
            results.append(paths.ids[match[1]] + ('.'+match[2] if match[2] else ''))
        require(state == 'Open' or results, 'Missing result for ' + key)
        answer['results'] = results
    return answer


def read_question(h, header, paths):
    # A marked completion block declares that the sections exhaust the question.
    main, *sections = re.split(r'^## (Q-.*)$', header, flags=re.M)
    if sections:
        main, count = re.subn(r'^<!-- completion -->\n(?:\*\*Completion\*\* [^\n]*\n)?<!-- /completion -->$',
                              '', main, flags=re.M)
        require(count == 1 and len(sections) >= 4, 'Invalid multipart question ' + h)
    else:
        require('<!-- completion -->' not in main, 'Missing subquestions ' + h)
    question = read_answer(h, main, paths, aggregate=bool(sections))
    if sections:
        parts = {}
        for key, text in zip(sections[::2], sections[1::2]):
            require(re.fullmatch(h+r'\.[a-z]+', key) and key not in parts, 'Invalid subquestion ' + key)
            parts[key] = read_answer(key, text, paths, part=True)
        question['parts'] = list(parts.values())
        question.update(summarize_answers(question['parts']))
    return question


def topic_order(tags, nodes, proofs):
    """Order the entries of one topic without changing any proof or its inputs."""
    if len(tags) < 2:
        return list(tags)

    def rank(tag):
        return nodes[tag]['title'].casefold(), tag

    # Walk exact proofs before projecting onto the topic. A part belongs to
    # its statement, but a supporting result is not its owner's statement.
    members = set(tags)
    needs = {}
    for tag in tags:
        premises = {unit(k) for proof in proofs[tag] if not nodes[proof]['stopped']
                    for k in order(nodes, proof)[2]}
        needs[tag] = (premises & members) - {tag}

    # Exact cycles have already been rejected. Independent parts or different
    # proofs can nevertheless refer across entries in both directions. Merge
    # only these display cycles; retain all constraints to and from the block.
    blocks = {tag: [tag] for tag in tags}
    while True:
        graph = TopologicalSorter(needs)
        try:
            graph.prepare()
            break
        except CycleError as error:
            cycle = set(error.args[1])
            first = min(cycle, key=rank)
            joined = [item for tag in cycle for item in blocks.pop(tag)]
            blocks[first] = sorted(joined, key=rank)
            parents = set().union(*(needs.pop(tag) for tag in cycle))
            needs[first] = parents - cycle
            for deps in needs.values():
                if deps & cycle:
                    deps.difference_update(cycle)
                    deps.add(first)

    # Reconsider newly available titles after each entry, not after a whole layer.
    ready, result = [], []
    while graph.is_active():
        for tag in graph.get_ready():
            heappush(ready, rank(tag))
        _, tag = heappop(ready)
        result.extend(blocks[tag])
        graph.done(tag)
    return result


class Catalogue:
    def __init__(self, root=ROOT, starting_topic=None):
        self.root = Path(root).resolve()
        self.pages, self.questions, self.nodes = {}, {}, {}
        self.modules = defaultdict(list)
        self.auxiliary = set()
        self.source, self.files, self.allowed = {}, {}, set()
        self.proofs, self.supporting_results, self.manifests = {}, {}, {}
        self.paths = ResultPaths()
        # Resolve all result locations before reading cross-links from topic pages.
        for directory in sorted((self.root/'math/results').iterdir()):
            manifest = directory/'result.json'
            require(directory.is_dir() and not directory.is_symlink() and manifest.is_file()
                    and not manifest.is_symlink(), 'Invalid result path ' + str(directory))
            data = json.loads(manifest.read_text(encoding='utf-8'), object_pairs_hook=unique_object)
            require(isinstance(data, dict), 'Invalid manifest in ' + directory.name)
            self.paths.register(data.get('id'), directory.name)
            self.manifests[data['id']] = data
        self.topic_paths = {}
        self.topic_msc, self.extra_msc = {}, {}
        for prefix in CATEGORIES:
            self.read_topics(prefix)
        # Moving a directory must not reorder the catalogue or its dependency lists.
        for tag in sorted(self.manifests):
            try:
                self.read_result(tag)
            except (ValueError, OSError) as exc:
                raise ValueError(f'{tag}: {exc}') from exc
        require(self.nodes, 'No results found')
        verify_graph(self.nodes)
        for key, node in self.nodes.items():
            if not node['stopped']:
                for edge in node['needs']:
                    require(not self.nodes[edge['id']]['stopped'], key+' relies on a suspended proof '+edge['id'])
        for key, node in self.nodes.items():
            for edge in node['needs']:
                self.nodes[edge['id']]['users'].append(key)
        # A shared lemma keeps its own ID and proof, but must serve a listed result.
        if self.auxiliary:
            used = {family(key) for tag in self.listed_results for proof in self.proofs[tag]
                    for key in self.closure(proof)}
            require(self.auxiliary <= used, 'Unused auxiliary lemma')
        for module in self.pages:
            tags = self.modules[module]
            require(tags or module == starting_topic, 'Empty topic ' + module)
            self.modules[module] = topic_order(tags, self.nodes, self.proofs)
        for h, question in self.questions.items():
            if h == starting_topic and not self.modules[h]:
                continue
            if question['completion'] != 'Open':
                require(any(not self.nodes[k]['stopped'] for tag in self.modules[h] for k in self.proofs[tag]),
                        'Reassess completion: no active proof for ' + h)
            for part in question.get('parts', []):
                for key in part['results']:
                    require(key in self.nodes and family(key) in self.modules[h], 'Wrong result for ' + part['id'])
                if part['completion'] != 'Open':
                    require(any(not self.nodes[proof]['stopped']
                                for key in part['results'] for proof in self.proofs[unit(key)]),
                            'Reassess completion: no active proof for ' + part['id'])
            url = question['source']['url']
            require(any(ref['url'] == url for key, n in self.nodes.items() if family(key) in self.modules[h]
                        for ref in n['refs']), 'Missing question reference ' + h)

    @property
    def listed_results(self):
        return self.manifests.keys() - self.auxiliary

    def topics_for(self, key):
        data = self.manifests[family(key)]
        return [data['module'], *data.get('also_answers', [])]

    def msc_for(self, key):
        """References from other questions never change the result's own subject."""
        owner = family(key)
        home = self.manifests[owner]['module']
        return self.topic_msc[home] + self.extra_msc[owner]

    def read_topics(self, prefix):
        # The heading identifies a topic; the filename only locates its page.
        folder = self.root/'math'/DIRECTORIES[prefix]
        topics = {}
        for path in sorted(folder.glob('*.md')):
            rel = path.relative_to(self.root).as_posix()
            require(path.is_file() and not path.is_symlink() and portable_slug(path.stem),
                    'Invalid topic filename ' + rel)
            raw = path.read_text(encoding='utf-8')
            title, h = read_heading(raw.partition('\n')[0], MODULE, 'Invalid topic heading ' + rel)
            require(h[0] == prefix, 'Wrong topic directory for ' + h + ': ' + rel)
            require(h not in topics, 'Duplicate topic ID ' + h + ': ' + rel)
            require(len(re.findall(CONTENTS, raw, re.S)) == 1, 'Missing contents block ' + h)
            header = raw.split('<!-- contents -->', 1)[0]
            self.topic_msc[h] = read_codes(header, h)
            topics[h] = (rel, title, raw, header)
        # The ID breaks ties only for equal titles within a subject group.
        for h in sorted(topics, key=lambda k: (self.topic_msc[k][0][:3], topics[k][1].casefold(), k)):
            rel, title, raw, header = topics[h]
            self.topic_paths[h] = rel
            self.pages[h] = title
            self.source[rel] = raw
            self.allowed.add(rel)
            if prefix == 'Q':
                self.questions[h] = read_question(h, header, self.paths)
            else:
                require(not re.search(r'^\*\*Completion\*\*', header, re.M),
                        'Completion belongs to a public question: ' + h)

    def read_result(self, tag):
        data = self.manifests[tag]
        require(set(data) <= {'id', 'module', 'also_answers', 'proofs', 'supporting_results', 'files', 'auxiliary'},
                'Unknown metadata field')
        module = data.get('module')
        require(isinstance(module, str) and module in self.pages, 'Unknown module')
        if 'also_answers' in data:
            extra = data['also_answers']
            require(isinstance(extra, list) and extra and
                    all(isinstance(q, str) and q in self.questions for q in extra),
                    'Expected additional public questions')
            require(module not in extra and len(set(extra)) == len(extra), 'Duplicate question')
        if 'auxiliary' in data:
            require(data['auxiliary'] is True and module not in self.questions and 'also_answers' not in data,
                    'An auxiliary lemma cannot be a question answer or an independent entry')
            self.auxiliary.add(tag)
        else:
            for topic in self.topics_for(tag):
                self.modules[topic].append(tag)
        self.allowed.add(self.paths.folder(tag)+'/result.json')
        self.read_unit(tag, module, data)
        supporting = data.get('supporting_results', {})
        require(isinstance(supporting, dict), 'Expected an object of supporting results')
        self.supporting_results[tag] = []
        for code, item in sorted(supporting.items()):
            require(re.fullmatch(ITEM, code) and isinstance(item, dict) and set(item) <= {'proofs','files'},
                    'Invalid item ' + code)
            child = tag+'.'+code
            self.supporting_results[tag].append(child)
            self.read_unit(child, module, item)

    def load(self, rel):
        self.allowed.add(rel)
        text = (self.root/rel).read_text(encoding='utf-8')
        require(len(re.findall(NAV, text, re.S)) == 1, 'Expected one navigation block in ' + rel)
        self.source[rel] = text
        return re.sub(NAV, '', text, flags=re.S)

    def read_unit(self, tag, module, data):
        self.allowed.add(self.paths.route_path(tag))
        files = data.get('files', [])
        require(isinstance(files, list), 'Expected a list of attachments')
        for name in files:
            require(isinstance(name, str) and portable_name(name)
                    and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*\.(tex|pdf|lean|bib)', name),
                    'Invalid attachment name')
            rel = self.paths.folder(tag)+'/'+name
            require((self.root/rel).is_file(), 'Missing attachment ' + name)
            self.allowed.add(rel)
        require(len(files) == len({name.casefold() for name in files}), 'Duplicate attachment')
        self.files[tag] = files
        text = self.load(self.paths.claim_link(tag))
        block = r'<!-- proofs -->.*?<!-- /proofs -->'
        require(len(re.findall(block, text, re.S)) == 1, 'Expected one proofs block in ' + tag)
        text = re.sub(block, '', text, flags=re.S)
        if tag == family(tag):
            extra = read_codes(text, tag, inherited=self.topic_msc[module])
            self.extra_msc[tag] = extra
            if extra:
                require(FIELD in text.partition('**Claim**')[0], 'Place MSC before the claim: '+tag)
                text = re.sub('^'+re.escape(FIELD)+r'.*$', '', text, flags=re.M)
        else:
            require(FIELD not in text, 'Use the owning result for MSC: '+tag)
        chunks = re.split(r'(?=^## )', text, flags=re.M)
        claims = {}
        for i, chunk in enumerate(chunks):
            heading, _, body = chunk.partition('\n')
            f = fields(body)
            if not i:
                title, key = read_heading(heading, re.escape(tag), 'Invalid title ' + tag)
            else:
                part = re.fullmatch('## Part ([a-z]+)', heading)
                require(part, 'Invalid part heading ' + heading)
                key, title = tag+'.'+part[1], f.pop('Title', '')
            require(key not in claims and set(f) == {'Claim'} and title and f['Claim'], 'Invalid claim ' + key)
            claims[key] = (title, f['Claim'])
        proofs = data.get('proofs')
        require(isinstance(proofs, dict) and 'main' in proofs, 'Missing main proof ' + tag)
        self.proofs[tag] = []
        for name in sorted(proofs, key=lambda x: (x != 'main', x)):
            require(portable_slug(name) and portable_name(name+'.md'), 'Invalid proof name ' + name)
            spec = proofs[name]
            self.read_proof(tag, module, claims, name, spec)

    def read_proof(self, tag, module, claims, name, spec):
        suffix = '' if name == 'main' else ':'+name
        key = tag+suffix
        self.proofs[tag].append(key)
        text = self.load(self.paths.proof_link(key))
        chunks = re.split(r'(?=^## )', text, flags=re.M)
        require(len(chunks) == len(claims), 'Proof must cover every part of ' + tag)
        multi = len(claims) > 1
        require(isinstance(spec, dict) and set(spec) == ({'parts'} if multi else {'inputs'}),
                'Expected exactly one dependency declaration for ' + key)
        if multi:
            parts = spec['parts']
            require(isinstance(parts, dict) and {tag+'.'+letter for letter in parts} == set(claims)-{tag},
                    'Incorrect part list in ' + key)
        for claim, chunk in zip(claims, chunks):
            node_id = claim+suffix
            heading, _, body = chunk.partition('\n')
            require(len(re.findall(INPUTS, body, re.S)) == 1, 'Expected one input block in ' + node_id)
            body = re.sub(INPUTS, '', body, flags=re.S)
            f = fields(body)
            allowed = {'Argument', 'References'}
            if claim == tag:
                allowed.update(('Notes', 'Scope', 'Warning'))
            require('Argument' in f and set(f) <= allowed and all(f.values()),
                    'Missing or unexpected proof field in ' + node_id)
            title, statement = claims[claim]
            if claim == tag:
                read_heading(heading, re.escape(key), 'Incorrect proof heading ' + key)
                notes = f.get('Notes', '')
                scope = f.get('Scope', '')
                warning = f.get('Warning', '')
                require(not warning or re.fullmatch(r'Do not cite\. \S.*', warning),
                        'Expected Do not cite. followed by a reason in ' + key)
                kind = 'group' if multi else 'result'
                needs = ([dict(id=k+suffix, use='Read this part independently.') for k in claims if k != tag]
                         if multi else parse_inputs(spec['inputs']))
            else:
                letter = claim.rsplit('.', 1)[1]
                require(heading == '## Part ' + letter, 'Part order differs from claim ' + key)
                kind, needs = 'part', parse_inputs(parts[letter])
            for field in (statement, f['Argument'], notes, scope, warning):
                require(not re.search(r'(?i)(?:file:/|/(?:home|tmp|workspace)/|\.(?:tex|pdf|zip|py)\b(?!\))|companion archive|linked manuscript|unpublished (?:draft|manuscript))',field), 'Nonportable reference ' + node_id)
                require(not re.search(r'\]\((?:\.{1,2}/|[a-z]+://)',field), 'Use References or result.json: ' + node_id)
                require(field.count('$') % 2 == 0, 'Math delimiters in ' + node_id)
            refs = parse_refs(f.get('References',''))
            self.nodes[node_id] = dict(module=module, parent=key if claim != tag else None, title=title,
                claim=statement, argument=f['Argument'], notes=notes, scope=scope, warning=warning,
                needs=needs, users=[], refs=refs, link='../'+self.paths.proof_link(node_id),
                statement='../'+self.paths.claim_link(node_id), claimId=claim, proof=name, kind=kind, stopped=bool(warning))

    def closure(self, key):
        return order(self.nodes, key)[2]

    def impact(self, key):
        require(key in self.nodes, 'Unknown result ' + key)
        targets = {key}
        if self.nodes[key]['kind'] == 'group':
            targets.update(e['id'] for e in self.nodes[key]['needs'])
        return [p for p in self.nodes if p not in targets and targets & self.closure(p)]

    def cautions(self, key):
        return sorted(k for k in self.closure(key) if self.nodes[k]['scope'] or self.nodes[k]['stopped'])

    def graph(self):
        def for_reader(answer):
            entry = dict(answer, label=answer_label(answer))
            if 'parts' in answer:
                entry['parts'] = [for_reader(part) for part in answer['parts']]
            return entry

        questions = {h: for_reader(q) for h, q in self.questions.items()}
        topics = {h: self.topic_msc[h] for h in self.pages}
        subjects = {k: self.msc_for(k) for k in sorted(self.manifests)}
        msc = dict(topics=topics, results=subjects, labels=labels_for([*topics.values(), *subjects.values()]))
        return dict(modules=self.pages, questions=questions, nodes=self.nodes, msc=msc,
                    categories=CATEGORIES, results={h: self.modules[h] for h in self.pages})

    def sync(self, write=False):
        from render import build
        expected = build(self)
        for name, text in expected.items():
            path = self.root/name
            if path.exists() and path.read_text(encoding='utf-8') == text:
                continue
            require(write, 'Run sync for ' + name)
            require(path.resolve().is_relative_to(self.root) and not path.is_symlink(), 'Unsafe path '+name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf-8', newline='\n')

    def check_files(self):
        return check_files(self.root, self.allowed)
