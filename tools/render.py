"""Derived navigation. Only the marked blocks in author files are writable."""
import json
import posixpath
import re
from model import CATEGORIES, COMPLETIONS, KEY, anchor, answer_label, family, order, require
from msc import LABELS


def link(src, target, text):
    path, sep, frag = target.partition('#')
    dest = posixpath.relpath(path, posixpath.dirname(src) or '.')
    return f'[{text}]({dest}{sep}{frag})'


def titled_link(src, target, title, key):
    """Link the title; leave the adjacent identifier selectable as plain code."""
    return link(src, target, title) + f' `{key}`'


def replace(text, name, rows):
    start, end = '<!-- '+name+' -->', '<!-- /'+name+' -->'
    pattern = start+'.*?'+end
    it = iter(rows)
    require(text.count(start) == text.count(end) == len(rows), 'Malformed block: ' + name)
    return re.sub(pattern, lambda m: start+'\n'+next(it)+'\n'+end, text, flags=re.S)


def english(text):
    return text


def chinese_page(name):
    return name.removesuffix('.md')+'.zh-CN.md'


def other_language(src, tr):
    name = posixpath.basename(src)
    if tr is english:
        return ' · [\u7b80\u4f53\u4e2d\u6587]('+chinese_page(name)+')'
    return ' · [English]('+name+')'


def result_entry(c, src, tag, tr=english):
    """Link to one statement and let the reader choose between arguments."""
    entry = '- '+titled_link(src, c.paths.claim_link(tag), c.nodes[tag]['title'], tag)
    if c.extra_msc[tag]:
        entry += ' · '+tr('Additional MSC')+': '+', '.join(f'`{code}`' for code in c.extra_msc[tag])
    count = len(c.proofs[tag])
    proof = (link(src, c.paths.proof_link(tag), tr('Proof')) if count == 1 else
             link(src, c.paths.claim_link(tag)+'#proofs', tr('{count} proofs').format(count=count)))
    warning = ' · '+tr('Do not cite') if all(c.nodes[k]['stopped'] for k in c.proofs[tag]) else ''
    return entry+' · '+proof+warning+' · '+link(src, c.paths.route_link(tag), tr('Proof route'))


def topic_links(c, src, tag):
    return ' · '.join(link(src, c.topic_paths[h], h) for h in c.topics_for(tag))


def result_pages(c, tag, out):
    src = c.paths.claim_link(tag)
    parent = family(tag)
    nav = [topic_links(c, src, tag), link(src, 'RESULTS.md', 'Results')]
    if parent in c.auxiliary:
        nav.insert(0, 'Auxiliary lemma')
    if parent != tag:
        nav.append(link(src, c.paths.claim_link(parent), parent))
    proofs, route_keys = [], []
    for key in c.proofs[tag]:
        n = c.nodes[key]
        proof = c.paths.proof_link(key)
        ids = [key] + ([e['id'] for e in n['needs']] if n['kind']=='group' else [])
        route_keys.extend(ids)
        warning = ' · Do not cite' if n['stopped'] else ''
        proofs.append('- '+link(src, proof, n['proof'])+warning+' · '+link(src, c.paths.route_link(key), 'Proof route'))
        if len(ids) > 1:
            proofs.extend('  - '+titled_link(src, c.paths.proof_link(k), c.nodes[k]['title'], k)+' · '+
                          link(src, c.paths.route_link(k), 'Proof route') for k in ids[1:])
        crumb = [titled_link(proof, src, 'Statement', tag), topic_links(c, proof, tag),
                 link(proof, c.paths.route_link(key), 'Proof route')]
        body = replace(c.source[proof], 'navigation', [' · '.join(crumb)])
        blocks = []
        for k in ids:
            node = c.nodes[k]
            if node['kind']=='group':
                content = '**Parts** '+', '.join(link(proof, c.paths.proof_link(t), t) for t in ids[1:])
            elif node['needs']:
                content = '**Inputs**\n\n'+'\n'.join('- '+link(proof, c.paths.proof_link(e['id']),e['id'])+
                    ' — '+e['use'] for e in node['needs'])
            else:
                content = '**Inputs** None'
            if node['kind']=='part':
                content = link(proof, c.paths.claim_link(k), node['title'])+'\n\n'+content
            blocks.append(content)
        out[proof] = replace(body, 'inputs', blocks)
    if c.files[tag]:
        proofs += ['', '**Files** '+ ' · '.join(link(src, c.paths.folder(tag)+'/'+p,p) for p in c.files[tag])]
    if c.supporting_results.get(tag):
        proofs += ['', '## Supporting results', '']
        proofs.extend('- '+titled_link(src, c.paths.claim_link(k), c.nodes[k]['title'], k)
                      for k in c.supporting_results[tag])
    body = replace(c.source[src], 'navigation', [' · '.join(nav)])
    out[src] = replace(body, 'proofs', ['## Proofs\n\n'+'\n'.join(proofs)])
    out[c.paths.route_path(tag)] = routes(c, tag, route_keys)


def routes(c, tag, keys):
    src = c.paths.route_path(tag)
    rows = ['# Proof route', '', topic_links(c, src, tag)+' · '+
            link(src,'RESULTS.md','Results'), '', 'Read the numbered steps in order. Each premise comes before '
            'the step that uses it. Shared premises appear only once.', '']
    for key in keys:
        n = c.nodes[key]
        # The fragment must not depend on the title or Markdown's heading slug.
        rows += [f'<a name="{anchor(key)}"></a>', '']
        warning = ' · Do not cite' if n['stopped'] else ''
        rows += ['## '+titled_link(src, c.paths.claim_link(key), n['title'], key), '',
                 link(src, c.paths.proof_link(key), 'Proof')+warning, '']
        if n['users']:
            rows += ['**Used directly by** '+', '.join(link(src,c.paths.proof_link(k),k) for k in n['users']),'']
        for k in c.cautions(key):
            premise = c.nodes[k]
            rows += [link(src,c.paths.proof_link(k),k)+' — '+(premise['warning'] or premise['scope']), '']
        rows.extend(f'{i}. '+titled_link(src, c.paths.proof_link(k), c.nodes[k]['title'], k)
                    for i,k in enumerate(order(c.nodes,key)[0],1))
        rows.append('')
    return '\n'.join(rows)


def guide_navigation(src, tr):
    return tr('[Home](../README.md) · [Results](../RESULTS.md) · [Reading guide](READING-GUIDE.md)')+other_language(src, tr)


# Match standalone IDs outside inline code, formulas, URLs and existing links.
PROSE_ID = re.compile(
    r'`[^`]*`|\$\$.*?\$\$|\$[^$]*\$|https?://[^\s]+|\[[^\]]*\]\([^)]*\)|'
    rf'(?<![A-Za-z0-9_/-])({KEY})(?![A-Za-z0-9_-]|\.[A-Za-z0-9]|:[a-z])'
)


def open_cases(c, tr=english):
    """Question-level answers and proof-specific limitations have different owners."""
    src = 'docs/OPEN-CASES.md'
    rows = ['# '+tr('Open cases'), '', guide_navigation(src, tr), '',
            '## '+tr('Public questions'), '']
    # Keep named proofs and supporting results with their family in catalogue order.
    by_family = {}
    for proofs in c.proofs.values():
        for key in proofs:
            n = c.nodes[key]
            if n['scope'] and not n['stopped']:
                by_family.setdefault(family(key), []).append(key)
    limited = {h: [key for tag in tags for key in by_family.get(tag, ())]
               for h, tags in c.modules.items()}

    for tag in sorted(c.auxiliary):
        limited[c.manifests[tag]['module']].extend(by_family.get(tag, ()))

    def prose(text):
        def reference(match):
            key = match[1]
            if key not in c.nodes:
                return match[0]
            target = c.paths.proof_link(key) if ':' in key else c.paths.claim_link(key)
            return link(src, target, key)
        return PROSE_ID.sub(reference, tr(text))

    def topic_entry(h):
        title = titled_link(src, c.topic_paths[h], f'**{c.pages[h]}**', h)
        if h in c.questions:
            q = c.questions[h]
            rows.extend(['- '+title+' · '+tr(q['completion']), '',
                         '  '+tr('**Question**')+' '+prose(q['text']), '',
                         '  '+tr('**Answer and scope**')+' '+prose(q['scope']), ''])
        else:
            rows.append('- '+title)
        for key in limited.get(h, ()):
            n = c.nodes[key]
            proof = titled_link(src, c.paths.proof_link(key), n['title'], key)
            rows.append('  - '+proof+' — '+prose(n['scope']))
        if rows[-1]:
            rows.append('')

    pending = [h for h,q in c.questions.items() if q['completion'] in ('Open','Partial','Conditional')]
    if not pending:
        rows.extend([tr('No open cases are listed for public questions.'), ''])
    for h in pending:
        topic_entry(h)

    rows.extend(['## '+tr(CATEGORIES['T']), ''])
    topics = [h for h in c.pages if h.startswith('T-') and limited.get(h)]
    if not topics:
        rows.append(tr('No theoretical limitations are listed.'))
    for h in topics:
        topic_entry(h)
    return '\n'.join(rows)


def reference_index(c, tr=english):
    """Index exact editions without treating comparisons as dependencies."""
    src = 'docs/REFERENCES.md'
    by_url = {}
    for key,n in c.nodes.items():
        for ref in n['refs']:
            by_url.setdefault(ref['url'], []).append((key,ref))
    questions = {}
    for h,q in c.questions.items():
        questions.setdefault(q['source']['url'], []).append(h)

    def heading(url):
        names = [ref['label'].split(',',1)[0] for _,ref in by_url[url]]
        name = max(names, key=lambda s: (len(s),s))
        source = url.removeprefix('https://').replace('arxiv.org/abs/', 'arXiv:').replace('doi.org/', 'doi:')
        return name+' · '+source

    rows = ['# '+tr('References'), '', guide_navigation(src, tr), '',
            tr('Select a reference title to view the cited edition, or a result or part title '
               'to see the exact citation, assumptions and use.'), '',
            '- '+tr('**Result**: A mathematical result used directly in the proof.'),
            '- '+tr('**Method**: A technique adapted for the proof.'),
            '- '+tr('**Question**: The source of the problem or its formulation.'),
            '- '+tr('**Comparison**: Related work cited for comparison or context.'), '']
    for url in sorted(by_url, key=lambda u: (heading(u).casefold(),u)):
        rows += ['## ['+heading(url)+']('+url+')', '']
        if url in questions:
            rows += ['**'+tr('Original questions')+'**', '']
            ordered = sorted(questions[url], key=lambda h: (c.pages[h].casefold(), h))
            rows.extend('* '+titled_link(src, c.topic_paths[h], c.pages[h], h) for h in ordered)
            rows += ['', '**'+tr('Cited by')+'**', '']
        for key,ref in sorted(by_url[url], key=lambda item: (c.nodes[item[0]]['title'].casefold(), item[0])):
            n = c.nodes[key]
            warning = ' · '+tr('Do not cite') if n['stopped'] else ''
            role = ' + '.join(tr(r) for r in ref['role'].split(' + '))
            rows.append('- '+titled_link(src, c.paths.proof_link(key), n['title'], key)+warning+' · '+role)
        rows.append('')
    return '\n'.join(rows)


def result_index(c, tr=english):
    src = 'RESULTS.md'
    index = ['# '+tr('Results'), '',
             tr('[Home](README.md) · [Reading guide](docs/READING-GUIDE.md) · [References](docs/REFERENCES.md)')+other_language(src, tr), '',
             tr('| Collection | Topics | Results |'), '|---|---:|---:|']
    for prefix, name in CATEGORIES.items():
        topics = [h for h in c.pages if h.startswith(prefix+'-')]
        count = len({tag for h in topics for tag in c.modules[h]})
        name = tr(name)
        target = name.lower().replace(' ', '-')
        index.append(f'| [{name}](#{target}) | {len(topics)} | {count} |')
    index += [f'| **{tr("Total")}** | **{len(c.pages)}** | **{len(c.listed_results)}** |', '']
    for category, name in CATEGORIES.items():
        index += ['## '+tr(name),'']
        if category == 'Q':
            index += [tr('| Completion | Meaning |'), '|---|---|']
            index.extend(f'| {tr(label)} | {tr(meaning)} |' for label, meaning in COMPLETIONS.items())
            index.append('')
        previous = ''
        for h, title in c.pages.items():
            if h[0] != category:
                continue
            primary, *secondary = c.topic_msc[h]
            if previous and (category != 'Q' or primary[:3] != previous[:3]):
                index.append('')
            for width, level in ((2, '###'), (3, '####')):
                code = primary[:width]
                if code != previous[:width]:
                    index += [f'{level} {tr(LABELS[code])} `{code}`', '']
            previous = primary
            topic = c.topic_paths[h]
            codes = 'MSC 2020 · '+tr('Primary')+f': `{primary}`'
            if secondary:
                codes += ' · '+tr('Secondary')+': '+', '.join(f'`{code}`' for code in secondary)
            if h in c.questions:
                label = ' · '.join(tr(v) for v in answer_label(c.questions[h]).split(' · '))
                question = titled_link(src, topic, f'**{title}**', h)
                index += ['- '+question+' · '+label+'\\', '  '+codes]
                indent = '  '
            else:
                index += ['##### '+titled_link(src, topic, title, h), '', codes, '']
                indent = ''
            index.extend(indent+result_entry(c, src, tag, tr) for tag in c.modules[h])
        if previous:
            index.append('')
    return '\n'.join(index)


def build(c):
    out = {'reader/assets/data.js': 'const db = '+json.dumps(c.graph(), ensure_ascii=False, indent=2)+';'}
    for h, topic in c.topic_paths.items():
        body = c.source[topic]
        if 'parts' in c.questions.get(h, {}):
            body = replace(body, 'completion', ['**Completion** '+answer_label(c.questions[h])])
        contents = ['## Results', '', *(result_entry(c, topic, tag) for tag in c.modules[h])]
        out[topic] = replace(body, 'contents', ['\n'.join(contents)])
    for tag in c.proofs:
        result_pages(c,tag,out)
    translations = json.loads((c.root/'tools/zh-CN.json').read_text(encoding='utf-8'))

    def chinese(text):
        # Never reuse a translation after its source wording changes.
        return translations.get(text, text)

    for file, page in [('RESULTS.md', result_index), ('docs/OPEN-CASES.md', open_cases),
                       ('docs/REFERENCES.md', reference_index)]:
        out[file] = page(c)
        out[chinese_page(file)] = page(c, chinese)
    return {rel: text.rstrip()+'\n' for rel,text in out.items()}
