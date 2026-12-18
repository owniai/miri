"""Structural and regression tests. Fixtures are created only in temporary copies."""
import contextlib
import io
import json
import os
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from catalogue import Catalogue, parse_inputs, read_question, topic_order, unique_object
from checks import BILINGUAL, ReaderAssets
from render import build, chinese_page
from merge_ids import check_merge, registrations, sources
from miri import changes, next_item, scaffold
from msc import LABELS, read_codes
from model import (ROOT, KEY, MODULE, TAG, ResultPaths, allocate, anchor, answer_label, order,
                   parse_refs, portable_name, portable_slug, summarize_answers, unit, verify_graph)


def network(edges):
    return {k:dict(kind='result', needs=[dict(id=p) for p in deps]) for k,deps in edges.items()}


class GraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = Catalogue()
        cls.paths = cls.c.paths

    def test_next_id_command(self):
        cmd = [sys.executable, '-B', 'tools/miri.py', 'next-id']
        ids = subprocess.check_output(cmd, cwd=ROOT, encoding='utf-8').splitlines()
        self.assertEqual([key[0] for key in ids], list('TQCAR'))
        for key in ids:
            self.assertTrue(re.fullmatch(TAG if key[0] == 'R' else MODULE, key))
            self.assertNotIn(key, self.c.pages)
            self.assertNotIn(key, self.c.nodes)
        owner = 'R-N1THKI5I'
        child = subprocess.check_output(cmd+[owner], cwd=ROOT, encoding='utf-8').strip()
        self.assertRegex(child, re.escape(owner)+r'\.(?!00)[A-Z0-9]{2}$')
        self.assertNotIn(child, self.c.nodes)

    def test_ids(self):
        code='0123ABCD'
        for prefix in 'TQAC':
            self.assertTrue(re.fullmatch(MODULE, prefix+'-'+code))
        tag='R-'+code
        for suffix in ('','.01','.99.a:geometric','.aa'):
            self.assertTrue(re.fullmatch(KEY,tag+suffix))
        for bad in ('0'*8,'12','ABCD',code[:-1],code+'0',code*2,code.lower(),'Z'*7+'-'):
            self.assertFalse(re.fullmatch(KEY,'R-'+bad))
            self.assertFalse(re.fullmatch(MODULE,'Q-'+bad))
        for suffix in ('.0','.00','.001','.99.01','.A',':main',':../out',':two--words'):
            self.assertFalse(re.fullmatch(KEY,tag+suffix))
        self.assertFalse(re.fullmatch(KEY,'Q-'+code))
        paths = ResultPaths()
        paths.register(tag,'example-owner')
        self.assertEqual(paths.proof_link(tag+'.01.a:geometric'),
                         'math/results/example-owner/supporting-results/I-01/proofs/geometric.md#part-a')
        self.assertEqual(paths.claim_link(tag+'.01.a:geometric'),paths.claim_link(tag+'.01.a'))

    def test_uid_allocation(self):
        for prefix in 'TQCAR':
            uid=allocate(prefix,set())
            self.assertRegex(uid,'^'+prefix+'-[0-9A-Z]{8}$')
            self.assertNotEqual(uid[2:],'0'*8)
            used={prefix+'-'+'A'*8}
            # An all-zero draw and an occupied draw must both be retried.
            draws='0'*8+'A'*8+'0'*7+'B'
            with patch('model.secrets.choice',side_effect=draws):
                self.assertEqual(allocate(prefix,used),prefix+'-'+'0'*7+'B')
        with self.assertRaises(ValueError):
            allocate('Z',set())

    def test_supporting_codes(self):
        tag='R-9K5IEK0W'
        used={tag+'.X7'}
        with patch('model.secrets.choice',side_effect='00X70Q'):
            self.assertEqual(allocate(tag,used),tag+'.0Q')
        other='R-'+'Z'*8
        with patch('model.secrets.choice',side_effect='X7'):
            self.assertEqual(allocate(other,used),other+'.X7')
        for suffix in ('.ZZ','.0A.b:direct','.AB','.ab'):
            self.assertTrue(re.fullmatch(KEY,tag+suffix))
        for suffix in ('.0a','.aB','.ABC'):
            self.assertFalse(re.fullmatch(KEY,tag+suffix))
        self.assertNotEqual(anchor(tag+'.AB'), anchor(tag+'.ab'))
        self.assertEqual(self.paths.folder(tag+'.CO'),self.paths.folder(tag)+'/supporting-results/I-CO')

    def test_supporting_namespace_exhaustion(self):
        from itertools import product
        owner='R-'+'Z'*8
        stem=owner+'.'
        codes=product('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ',repeat=2)
        used={stem+''.join(digits) for digits in codes} - {stem+'00',stem+'ZZ'}
        with patch('model.secrets.choice',side_effect=lambda options:options[0]):
            self.assertEqual(allocate(owner,used),stem+'ZZ')
            used.add(stem+'ZZ')
            with self.assertRaisesRegex(ValueError,'Namespace exhausted'):
                allocate(owner,used)

    def test_result_directory_constraints(self):
        paths = ResultPaths()
        paths.register('R-Z9FJJT9V','finite-limits')
        with self.assertRaisesRegex(ValueError,'Duplicate result ID'):
            paths.register('R-Z9FJJT9V','different-name')
        for name in ('finite-limits','Finite-Limits'):
            with self.assertRaisesRegex(ValueError,'Duplicate result directory'):
                paths.register('R-AHFI9TZL',name)
        for name in ('', '..', '../other', 'not/a/slug', 'aux', 'com1', 'a--b'):
            with self.assertRaisesRegex(ValueError,'Invalid result directory'):
                paths.register('R-AHFI9TZL',name)
        self.assertEqual(paths.names,{'R-Z9FJJT9V':'finite-limits'})

    def test_cycle_missing_and_self_support(self):
        x,y='R-'+'A'*8,'R-'+'B'*8
        z=x+':other'
        for edges in ({x:[y],y:[x]}, {x:[x]}, {x:[y]}, {x:[],y:[x],z:[y]}):
            with self.assertRaises(ValueError):
                verify_graph(network(edges))

    def test_inputs(self):
        edge={'id':'R-9K5IEK0W','use':'Apply the criterion.'}
        self.assertEqual(parse_inputs([]),[])
        for bad in ('Pending',[edge,edge],[dict(edge, id='missing')],[dict(edge,use='')],
                    [dict(edge,extra='x')]):
            with self.assertRaises(ValueError):
                parse_inputs(bad)
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}',object_pairs_hook=unique_object)

    def test_shared_inputs(self):
        x,y,z,t=['R-'+digit*8 for digit in '1234']
        g=network({x:[],y:[x],z:[x],t:[y,z]})
        self.assertEqual(order(g,t)[0],[x,y,z,t])
        self.assertEqual(order(g,t,[y])[0],[x,z,t])

    def test_parts(self):
        ns=self.c.nodes
        self.assertEqual(order(ns,'R-9K5IEK0W.a')[0],['R-IU8G4KXR.a','R-9K5IEK0W.a'])
        self.assertEqual(len(order(ns,'R-9K5IEK0W.d')[0]),14)
        self.assertEqual(len(order(ns,'R-9K5IEK0W.d',['R-IU8G4KXR'])[0]),5)
        self.assertIn('R-QVFO2EEC.c',order(ns,'R-QVFO2EEC.d')[0])
        self.assertNotIn('R-9K5IEK0W.a',self.c.impact('R-IU8G4KXR.b'))
        self.assertIn('R-9K5IEK0W.d',self.c.impact('R-IU8G4KXR.b'))
        self.assertIn('R-9K5IEK0W.b',self.c.impact('R-IU8G4KXR'))

    def test_cross_topic(self):
        self.assertEqual(order(self.c.nodes,'R-I570DK26')[0],['R-5EWYXAQK','R-7G0GLGWL','R-Z8KSNS3C','R-7M35YB50','R-I570DK26'])
        self.assertIn('R-N1THKI5I',self.c.impact('R-B1MF01HU'))

    def test_proof_boundaries(self):
        c=self.c
        for k in ('R-85S4E2BL','R-C6HEK49P'):
            self.assertIn('R-4JWSHFMK',c.closure(k))
        self.assertIn('R-9DISV64S',c.closure('R-PMWR6QPL'))
        self.assertNotIn('R-ZXWOD1SB',c.closure('R-PMWR6QPL'))
        for k in ('R-GVFGINUQ','R-MFJE6KV1'):
            self.assertIn(k,c.closure('R-P1FARDBS'))
        for k in ('R-P1FARDBS','R-ZXWOD1SB','R-85JOMVK3'):
            self.assertIn('R-W1JI7YHV',c.closure(k))
        self.assertNotIn('R-P1FARDBS',c.cautions('R-P1FARDBS'))
        self.assertNotIn('R-ZXWOD1SB',c.closure('R-85JOMVK3'))
        self.assertNotIn('R-9DISV64S',c.closure('R-ZXWOD1SB'))
        for k in ('R-ZXWOD1SB','R-85JOMVK3','R-NAVOD6CC','R-GPQ7OA2Q'):
            self.assertIn(k,c.cautions(k))
        self.assertIn('R-SSR0OK7W',c.closure('R-GPQ7OA2Q'))

    def test_sources_and_reverse_edges(self):
        for url in ('file:///path','https://127.0.0.1/a','../something','https://localhost/a','https://a.local/a'):
            with self.assertRaises(ValueError):
                parse_refs('- [Reference]('+url+') — Theorem.')
        for key,node in self.c.nodes.items():
            for edge in node['needs']:
                self.assertIn(key,self.c.nodes[edge['id']]['users'])
            self.assertTrue(node['argument'])
            self.assertEqual(node['stopped'],bool(node['warning']))
            self.assertTrue((ROOT/self.paths.claim_link(key).split('#')[0]).is_file())
            self.assertTrue((ROOT/self.paths.proof_link(key).split('#')[0]).is_file())

    def test_portable_paths(self):
        # Some hosts cannot even create these names as negative fixtures.
        for name in ('aux', 'con', 'com1', 'prn', 'lpt9', 'nul'):
            self.assertFalse(portable_slug(name))
            self.assertFalse(portable_name(name.upper()+'.proof.tex'))
        for name in ('.', '..', 'a.', 'x ', 'a:b', r'a\b', 'x/y', 'a'*256):
            self.assertFalse(portable_name(name))
        for name in ('console', 'auxiliary', 'com10', 'com1-example'):
            self.assertTrue(portable_slug(name))

    def test_redirected_export(self):
        out = subprocess.check_output([sys.executable, '-B', 'tools/miri.py', 'export'], cwd=ROOT,
                                      env=dict(os.environ, PYTHONIOENCODING='ascii'))
        self.assertNotIn(b'\r', out)
        self.assertEqual(json.loads(out.decode('utf-8')), self.c.graph())

    def test_offline_assets(self):
        with tempfile.TemporaryDirectory() as d:
            entry=Path(d)/'index.html'
            assets=entry.parent/'assets'
            assets.mkdir()
            (assets/'main.js').write_text('', encoding='utf-8', newline='\n')
            entry.write_text('<script src="assets/main.js"></script>', encoding='utf-8', newline='\n')
            ReaderAssets(entry)
            for url in ('assets/missing.js','assets/Main.js',r'assets\main.js','../main.js','https://example.org/main.js'):
                entry.write_text(f'<script src="{url}"></script>', encoding='utf-8', newline='\n')
                with self.assertRaisesRegex(ValueError,'Missing or nonlocal'):
                    ReaderAssets(entry)

    def test_results_index(self):
        text=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        self.assertNotIn('†',text)
        self.assertIn(f'| **Total** | **{len(self.c.pages)}** | **{len(self.c.listed_results)}** |',text)
        listed = [tag for tags in self.c.modules.values() for tag in tags]
        self.assertCountEqual(re.findall(r'^(?:  )?- \[.+?\]\([^)]+\) `('+TAG+r')`',text,re.M),listed)
        self.assertEqual(set(listed),self.c.listed_results)
        for prefix, name in [('T','Theory'), ('Q','Public questions'), ('C','Constructions and counterexamples'), ('A','Applications')]:
            topics=[h for h in self.c.pages if h.startswith(prefix+'-')]
            total=len({k for h in topics for k in self.c.modules[h]})
            self.assertIn(f'| [{name}](#{name.lower().replace(" ","-")}) | {len(topics)} | {total} |',text)

    def test_title_links_and_badges(self):
        index=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        for h,topic in self.c.pages.items():
            path=self.c.topic_paths[h]
            heading = f'- [**{topic}**]' if h in self.c.questions else f'##### [{topic}]'
            self.assertIn(f'{heading}({path}) `{h}`',index)
            page=(ROOT/path).read_text(encoding='utf-8')
            self.assertEqual(page.splitlines()[0],f'# {topic} `{h}`')
            for tag in self.c.modules[h]:
                title=self.c.nodes[tag]['title']
                claim=self.paths.claim_link(tag)
                self.assertIn(f'- [{title}]({claim}) `{tag}` · ',index)
                relative=posixpath.relpath(claim,posixpath.dirname(path))
                self.assertIn(f'- [{title}]({relative}) `{tag}` · ',page)
        refs=(ROOT/'docs/REFERENCES.md').read_text(encoding='utf-8')
        for key,node in self.c.nodes.items():
            if node['refs']:
                self.assertIn(f'- [{node["title"]}](../{self.paths.proof_link(key)}) `{key}`',refs)
            # When a premise has no adjacent title its ID remains the link.
            if node['needs']:
                src=self.paths.proof_link(key).split('#')[0]
                proof=(ROOT/src).read_text(encoding='utf-8')
                for edge in node['needs']:
                    k=edge['id']
                    dest=posixpath.relpath(self.paths.proof_link(k),posixpath.dirname(src))
                    self.assertIn(f'[{k}]({dest})',proof)

    def test_proof_order_command(self):
        key='R-9K5IEK0W.d'
        known=['R-IU8G4KXR']
        output=subprocess.check_output([sys.executable, '-B', 'tools/miri.py', 'proof-order', key,
                                        '--known', *known, '--json'], cwd=ROOT, encoding='utf-8')
        steps,cuts,_=order(self.c.nodes,key,known)
        self.assertEqual(json.loads(output),dict(steps=steps,accepted=cuts,cautions=self.c.cautions(key)))

    def test_readable_routes(self):
        index=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        paths=re.findall(r'\[Proof route\]\(([^)]+)\)',index)
        self.assertCountEqual(paths,[self.paths.route_path(k) for keys in self.c.modules.values() for k in keys])
        for tag in self.c.proofs:
            text=(ROOT/self.paths.route_path(tag)).read_text(encoding='utf-8')
            self.assertEqual(text.splitlines()[0], '# Proof route')
            keys=[k for k in self.c.nodes if unit(k)==tag]
            self.assertEqual(re.findall(r'^## \[.+?\]\([^)]+\) `([^`]+)`$',text,re.M),keys)
            self.assertEqual(re.findall(r'^<a name="([^"]+)"></a>$',text,re.M),[anchor(k) for k in keys])
            self.assertNotIn('†',text)
        example=(ROOT/self.paths.route_path('R-9K5IEK0W')).read_text(encoding='utf-8')
        title=self.c.nodes['R-9K5IEK0W.a']['title']
        self.assertIn(f'<a name="r-9k5iek0w-a"></a>\n\n## [{title}](README.md#part-a) `R-9K5IEK0W.a`\n',example)
        self.assertIn(f'2. [{title}](proofs/main.md#part-a) `R-9K5IEK0W.a`',example)

    def test_question_completion(self):
        index=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        entries=re.findall(r'^- \[\*\*.+?\*\*\]\([^)]+\) `(Q-[0-9A-Z]{8})` · (.+)\\$',index,re.M)
        self.assertCountEqual(entries,[(h,answer_label(q)) for h,q in self.c.questions.items()])
        self.assertNotRegex(index,r'(?m)^(?:  )?- \[.*\]\([^)]+\) `R-.* · (?:Open|Partial|Conditional|Complete|Strengthened)$')
        self.assertTrue(all(q['scope'] and '](' not in q['scope'] for q in self.c.questions.values()))

    def test_question_list_hierarchy(self):
        index=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        section=index.split('\n## Public questions\n',1)[1].split('\n## ',1)[0]
        self.assertNotIn('\n##### ',section)
        groups=re.findall(r'^#### [^\n]+ `([^`]+)`\n\n(.*?)(?=^###|\Z)',section,re.M|re.S)
        self.assertEqual([code for code,_ in groups],
                         list(dict.fromkeys(self.c.topic_msc[h][0][:3] for h in self.c.questions)))
        for code,body in groups:
            topics=[h for h in self.c.questions if self.c.topic_msc[h][0][:3]==code]
            self.assertTrue(body.startswith('- [**'),code)
            items=re.split(r'^- ',body.strip(),flags=re.M)[1:]
            self.assertEqual(len(items),len(topics),code)
            for item,h in zip(items,topics):
                title,msc,*results=item.splitlines()
                self.assertIn(f'`{h}` · ',title)
                self.assertTrue(title.endswith('\\'),h)
                self.assertTrue(msc.startswith(f'  MSC 2020 · Primary: `{self.c.topic_msc[h][0]}`'),h)
                self.assertEqual(len(results),len(self.c.modules[h]),h)
                for row,tag in zip(results,self.c.modules[h]):
                    self.assertTrue(row.startswith('  - ['),h)
                    self.assertIn(f']({self.paths.claim_link(tag)}) `{tag}`',row)

    def test_live_answer_labels(self):
        reader=self.c.graph()['questions']
        for h,q in self.c.questions.items():
            self.assertEqual(bool(q.get('conclusions')),q['completion']!='Open',h)
            label=reader[h]['label']
            self.assertEqual(label,answer_label(q),h)
            page=(ROOT/self.c.topic_paths[h]).read_text(encoding='utf-8')
            self.assertIn('**Completion** '+label+'\n',page,h)
            if q['completion'] in ('Partial','Conditional'):
                self.assertNotRegex(label,r'\b(?:Proved|Disproved)\b')
        self.assertEqual(reader['Q-P25SDCQ0']['label'],'Strengthened · Proved')
        self.assertEqual(reader['Q-ZIBSGFCM']['label'],'Strengthened · Disproved')
        self.assertEqual(reader['Q-X0WZZD8H']['label'],'Complete · Proved')
        self.assertEqual(reader['Q-K73UTKC3']['label'],'Complete · Disproved')
        self.assertEqual(reader['Q-26CGUUU0']['label'],'Complete · Mixed')

    def test_answer_rollup(self):
        def summary(*labels):
            rows=[]
            for label in labels:
                state,*kinds=label.split(' · ')
                rows.append(dict(completion=state,conclusions=kinds))
            return answer_label(summarize_answers(rows))
        yes='Strengthened · Affirmative'
        no='Complete · Negative'
        desc='Complete · Descriptive'
        self.assertEqual(summary('Open','Open'),'Open')
        self.assertEqual(summary('Open',yes),'Partial · Affirmative')
        self.assertEqual(summary(yes,no),'Strengthened · Mixed')
        self.assertEqual(summary(desc,no),'Complete · Disproved · Descriptive')
        self.assertEqual(summary(desc,desc),'Complete · Descriptive')
        self.assertEqual(summary('Partial · Negative',yes,desc),'Partial · Mixed · Descriptive')
        self.assertEqual(summary('Conditional · Negative',yes),'Conditional · Mixed')
        self.assertEqual(summary(no,no),'Complete · Disproved')

    def test_open_cases(self):
        text=(ROOT/'docs/OPEN-CASES.md').read_text(encoding='utf-8')
        def check_reference(match):
            key,target=match.groups()
            self.assertIn(key,self.c.nodes)
            path=self.paths.proof_link(key) if ':' in key else self.paths.claim_link(key)
            self.assertEqual(target,'../'+path)
            return key
        plain=re.sub(r'\[('+KEY+r')\]\(([^)]+)\)',check_reference,text)
        questions,theory=plain.split('\n## Theory\n')
        pending={h for h,q in self.c.questions.items() if q['completion'] in ('Open','Partial','Conditional')}
        for section,prefix in [(questions,'Q'),(theory,'T')]:
            groups=section.split('\n- ')[1:]
            expected=[]
            for h in self.c.pages:
                if not h.startswith(prefix+'-') or (prefix=='Q' and h not in pending):
                    continue
                entries=[]
                for tag in self.c.modules[h]:
                    for result in [tag,*self.c.supporting_results.get(tag,())]:
                        for key in self.c.proofs[result]:
                            n=self.c.nodes[key]
                            if n['scope'] and not n['stopped']:
                                entries.append(f'  - [{n["title"]}](../{self.paths.proof_link(key)}) `{key}` — '+n['scope'])
                if entries or h in pending:
                    expected.append((h,entries))
            self.assertEqual(len(groups),len(expected))
            for group,(h,entries) in zip(groups,expected):
                self.assertTrue(group.startswith(f'[**{self.c.pages[h]}**](../{self.c.topic_paths[h]}) `{h}`'))
                if h in pending:
                    self.assertIn('  **Question** '+self.c.questions[h]['text'],group)
                    self.assertIn('  **Answer and scope** '+self.c.questions[h]['scope'],group)
                self.assertEqual([line for line in group.splitlines() if line.startswith('  - ')],entries)

    def test_open_cases_inline_references(self):
        key='R-9K5IEK0W.d'
        target=f'[{key}](../{self.paths.claim_link(key)})'
        protected=f'`{key}` ${key}$ {target} https://example.org/{key} x{key}'
        with patch.dict(self.c.questions['Q-3H5Q4TPV'],scope=f'See {key}. {protected}'):
            pages=build(self.c)
        for name in ['docs/OPEN-CASES.md','docs/OPEN-CASES.zh-CN.md']:
            self.assertIn(f'See {target}. {protected}',pages[name])

    def test_reader_catalogue(self):
        graph=self.c.graph()
        self.assertEqual(list(graph['categories']),list('TQCA'))
        self.assertEqual(list(graph['results']),list(self.c.pages))
        listed=[k for tags in graph['results'].values() for k in tags]
        self.assertEqual(set(listed),self.c.listed_results)
        for topic,tags in graph['results'].items():
            self.assertIn(topic[0],graph['categories'])
            self.assertEqual(len(tags),len(set(tags)))
            self.assertCountEqual(tags,[k for k in self.c.listed_results if topic in self.c.topics_for(k)])
            page=(ROOT/self.c.topic_paths[topic]).read_text(encoding='utf-8').split('<!-- contents -->')[1]
            self.assertEqual(re.findall(r'^- \[.+?\]\([^)]+\) `('+TAG+r')`',page,re.M),tags)
        index=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        self.assertEqual(re.findall(r'^(?:  )?- \[.+?\]\([^)]+\) `('+TAG+r')`',index,re.M),listed)

    def test_topic_premises_and_title_priority(self):
        for tags in self.c.modules.values():
            pending=set(tags)
            needs={t:{unit(k) for p in self.c.proofs[t] if not self.c.nodes[p]['stopped']
                      for k in self.c.closure(p)}-{t} for t in tags}
            for tag in tags:
                ready=[t for t in pending if not pending.intersection(needs[t])]
                self.assertEqual(tag,min(ready,key=lambda t:(self.c.nodes[t]['title'].casefold(),t)))
                pending.remove(tag)

    def test_topic_order_across_topics_and_parts(self):
        a,b,c,x=['R-'+digit*8 for digit in '1234']
        nodes=network({a:[x],x:[b+'.a'],b:[b+'.a'],b+'.a':[],c:[]})
        nodes[b]['kind']='group'
        for k,title in zip((a,b,c),('Alpha','beta','Zeta')):
            nodes[k].update(title=title,stopped=False)
        proofs={k:[k] for k in (a,b,c)}
        # The unlisted intermediate x carries b.a into a's route. Once b is
        # listed, the newly eligible Alpha goes before the already ready Zeta.
        self.assertEqual(topic_order([c,a,b],nodes,proofs),[b,a,c])
        self.assertEqual(topic_order([a,c],nodes,proofs),[a,c])
        nodes[b]['title']='ALPHA'
        self.assertEqual(topic_order([b,a],nodes,proofs),[b,a])
        nodes[x]['needs']=[]
        self.assertEqual(topic_order([b,a],nodes,proofs),[a,b])

    def test_topic_order_supporting_and_alternative_proofs(self):
        a,b,c=['R-'+digit*8 for digit in '123']
        alt=a+':other'
        nodes=network({a:[b+'.X7'],b:[],b+'.X7':[],c:[],alt:[b]})
        for k in nodes:
            nodes[k].update(title=k,stopped=False)
        proofs={a:[a,alt],b:[b],c:[c]}
        self.assertEqual(topic_order([a,b,c],nodes,proofs),[b,a,c])
        nodes[alt]['stopped']=True
        self.assertEqual(topic_order([c,b,a],nodes,proofs),[a,b,c])
        nodes[b+'.X7']['needs']=[{'id':c}]
        self.assertEqual(topic_order([a,b,c],nodes,proofs),[b,c,a])

    def test_reciprocal_parts_are_not_a_proof_cycle(self):
        a,b,c,d=['R-'+digit*8 for digit in '1234']
        nodes=network({a:[a+'.a',a+'.b'],a+'.a':[b+'.b'],a+'.b':[d],
                       b:[b+'.a',b+'.b'],b+'.a':[a+'.b'],b+'.b':[],c:[b],d:[]})
        for k in nodes:
            nodes[k].update(title=k,stopped=False)
        nodes[a]['kind']=nodes[b]['kind']='group'
        verify_graph(nodes)
        proofs={k:[k] for k in (a,b,c,d)}
        before=order(nodes,c)
        self.assertEqual(topic_order([c,b,a,d],nodes,proofs),[d,a,b,c])
        self.assertEqual(order(nodes,c),before)

    def test_msc_fields(self):
        line='**MSC 2020** · Primary: `14J45`'
        second=' · Secondary: `32Q26`'
        self.assertEqual(read_codes(line,'topic'),['14J45'])
        self.assertEqual(read_codes(line+second,'topic'),['14J45','32Q26'])
        for invalid in ('',line+'\n'+line,line+second+', `14J45`',line+second+', `32Q26`',
                        line.replace('14J45','14J'),line.replace('14J45','14j45'),
                        line.replace('14J45','00Z00'),line+second.replace('32Q26','32P05')):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError,'MSC|32P05'):
                read_codes(invalid,'topic')
        self.assertEqual(read_codes('**MSC 2020** · Primary: `32P05` · Secondary: `32U15`','topic'),
                         ['32P05','32U15'])
        for invalid in (line,'**MSC 2020** · Secondary: `14J45`'):
            with self.assertRaisesRegex(ValueError,'MSC'):
                read_codes(invalid,'result',['14J45'])

    def test_msc_order_and_reader(self):
        graph=self.c.graph()
        msc=graph['msc']
        self.assertEqual(list(msc['topics']),list(graph['results']))
        self.assertEqual(set(msc['results']),set(self.c.manifests))
        index=(ROOT/'RESULTS.md').read_text(encoding='utf-8')
        expected=[]
        for category in graph['categories']:
            keys=[k for k in self.c.pages if k[0]==category]
            keys.sort(key=lambda k:(msc['topics'][k][0][:3],self.c.pages[k].casefold(),k))
            expected.extend(keys)
        self.assertEqual(re.findall(r'^(?:##### |- \[\*\*).*? `('+MODULE+r')`',index,re.M),expected)
        self.assertEqual(list(graph['results']),expected)
        for h,codes in msc['topics'].items():
            for width in (2,3):
                prefix=codes[0][:width]
                self.assertIn('#'*(width+1)+f' {LABELS[prefix]} `{prefix}`\n',index)
        for key,node in self.c.nodes.items():
            owner=key.split(':')[0].split('.')[0]
            codes=msc['results'][owner]
            self.assertEqual(codes,msc['topics'][node['module']]+self.c.extra_msc[owner])
            self.assertEqual(len(codes),len(set(codes)))
            self.assertEqual(self.c.msc_for(key),codes)
            self.assertTrue(all(c[:i] in msc['labels'] for c in codes for i in (2,3,5)))

    def test_shared_result_navigation(self):
        for key in self.c.proofs:
            topics=self.c.topics_for(key)
            for src in [self.paths.claim_link(key),self.paths.route_path(key),
                        *(self.paths.proof_link(k) for k in self.c.proofs[key])]:
                nav=(ROOT/src).read_text(encoding='utf-8').split('\n\n')[1]
                self.assertEqual(re.findall(r'\[(Q-[0-9A-Z]{8})\]',nav),[h for h in topics if h.startswith('Q-')])
        self.assertEqual(self.c.modules['Q-X0WZZD8H'],['R-0APNVLRS'])
        self.assertEqual(self.c.modules['Q-K73UTKC3'],['R-HOWHTXXS'])
        self.assertEqual(self.c.modules['Q-AAMQYSQE'],['R-LOT3UQ58'])
        self.assertEqual(self.c.modules['Q-UOY5W3ZT'],['R-762GFA9D'])

    def test_theorem_and_specialization(self):
        self.assertEqual(self.c.topics_for('R-JL1DNI6J'),['T-25G0W81X','Q-A29FX5R1'])
        self.assertEqual(self.c.modules['Q-A29FX5R1'],['R-JL1DNI6J'])
        self.assertEqual(self.c.modules['Q-EARY1HZM'],['R-AIINQRQL'])
        self.assertEqual(self.c.nodes['R-AIINQRQL']['needs'][0]['id'],'R-JL1DNI6J')
        self.assertNotIn('R-AIINQRQL',self.c.closure('R-JL1DNI6J'))
        self.assertIn('R-AIINQRQL',self.c.impact('R-JL1DNI6J'))
        self.assertIn('R-JL1DNI6J',self.c.graph()['results']['T-25G0W81X'])

    def test_reference_question_lists(self):
        expected = {}
        for h in sorted(self.c.questions, key=lambda h: (self.c.pages[h].casefold(), h)):
            url = self.c.questions[h]['source']['url']
            expected.setdefault(url, []).append(f'* [{self.c.pages[h]}](../{self.c.topic_paths[h]}) `{h}`')
        words = json.loads((ROOT/'tools/zh-CN.json').read_text(encoding='utf-8'))
        for file,label,cited in [('REFERENCES.md','Original questions','Cited by'),
                                 ('REFERENCES.zh-CN.md',words['Original questions'],words['Cited by'])]:
            text = (ROOT/'docs'/file).read_text(encoding='utf-8')
            found = {}
            for section in text.split('\n## ')[1:]:
                heading,body = section.split('\n\n',1)
                url = heading.split('](',1)[1][:-1]
                if url in expected:
                    title,questions,subtitle,results = body.split('\n\n',3)
                    self.assertEqual(title, f'**{label}**')
                    self.assertEqual(subtitle, f'**{cited}**')
                    self.assertTrue(results.startswith('- ['))
                    found[url] = questions.splitlines()
                else:
                    self.assertTrue(body.startswith('- ['))
                    self.assertNotIn(f'**{cited}**',body)
            self.assertEqual(found,expected)

    def test_citing_results_follow_title_order(self):
        expected = {}
        for key,node in self.c.nodes.items():
            for ref in node['refs']:
                expected.setdefault(ref['url'], []).append((node['title'].casefold(),key))
        expected = {url: [key for _,key in sorted(entries)] for url,entries in expected.items()}
        for file in ('REFERENCES.md','REFERENCES.zh-CN.md'):
            text = (ROOT/'docs'/file).read_text(encoding='utf-8')
            found = {}
            for section in text.split('\n## ')[1:]:
                heading,body = section.split('\n\n',1)
                url = heading.split('](',1)[1][:-1]
                found[url] = re.findall(r'^- \[.+?\]\([^)]+\) `('+KEY+r')`',body,re.M)
            self.assertEqual(found,expected)

    def test_question_sources_are_identified(self):
        for h, question in self.c.questions.items():
            refs = [ref for key, node in self.c.nodes.items()
                    if key.split(':')[0].split('.')[0] in self.c.modules[h] for ref in node['refs']]
            self.assertTrue(any(ref['url'] == question['source']['url'] and 'Question' in ref['role']
                                for ref in refs), h)

    def test_fixed_level_product_input(self):
        ideals, product, interval = 'R-7J2VSFX8', 'R-6PCK6E9W', 'R-T9FH39MA'
        self.assertEqual([e['id'] for e in self.c.nodes[product]['needs']], [ideals])
        self.assertEqual([e['id'] for e in self.c.nodes[interval]['needs']], [product])
        self.assertEqual(order(self.c.nodes, interval, [ideals])[0], [product, interval])
        self.assertEqual(order(self.c.nodes, interval, [product])[0], [interval])
        self.assertNotIn(ideals, self.c.impact(product))

    def test_separate_proof_inputs(self):
        self.assertNotIn('R-J7EC66OV',self.c.closure('R-0APNVLRS'))
        self.assertIn('R-J7EC66OV',self.c.closure('R-HOWHTXXS'))
        for key in ('R-6GDTHMA5','R-R32G2MA0'):
            self.assertIn('R-GIQX6AIM',self.c.closure(key))
        self.assertNotIn('R-6GDTHMA5',self.c.closure('R-R32G2MA0'))
        self.assertIn('R-VJAMNZPA',self.c.closure('R-LOT3UQ58'))
        for key in ('R-6GDTHMA5','R-R32G2MA0'):
            self.assertIn('R-J7EC66OV',self.c.closure(key))

    def test_shared_lemma(self):
        key = 'R-J7EC66OV'
        self.assertIn(key, self.c.auxiliary)
        self.assertEqual(self.c.listed_results | self.c.auxiliary, set(self.c.manifests))
        self.assertNotIn(key, self.c.listed_results)
        graph = self.c.graph()
        self.assertIn(key, graph['nodes'])
        self.assertIn(key, graph['msc']['results'])
        self.assertEqual(set(graph['nodes'][key]['users']),
                         {'R-GIQX6AIM', 'R-BTBK9VMM', 'R-6GDTHMA5', 'R-HOWHTXXS'})
        for file in ('RESULTS.md', 'RESULTS.zh-CN.md'):
            self.assertNotIn(key, (ROOT/file).read_text(encoding='utf-8'))

    def test_envelope_answers_are_separate(self):
        questions=['Q-FR1Y0A0M','Q-Q4P5TQK7','Q-MQO08S3Y','Q-73UAN72M','Q-YEZWJGQ1','Q-URBQHU5S','Q-WPTFDNDS']
        answers=['R-D3HGCTMO','R-AFF4QIIJ','R-AX9C89SY','R-KJ9MH6QI','R-8IWXPKYA','R-2MMMJEAA','R-WYFDVUYB']
        for h,key in zip(questions,answers):
            self.assertEqual(self.c.modules[h],[key])
            self.assertEqual(self.c.closure(key) & set(answers),{key})
        for key in ('R-KJ9MH6QI','R-8IWXPKYA'):
            self.assertTrue({'R-BBIVYPXK','R-XHL679SQ'} <= self.c.closure(key))

    def test_fixed_windows_and_counterexamples(self):
        for key in ('R-XH73ZCRI','R-TOZ6TBCJ'):
            self.assertTrue({'R-S4VYZ1FP','R-FIWMCX1V'}.isdisjoint(self.c.closure(key)))
        self.assertIn('R-S4VYZ1FP',self.c.closure('R-PBR9MLKV'))
        self.assertIn('R-FIWMCX1V',self.c.closure('R-CIEJGL4J'))
        for key in ('R-4LIH7O05','R-ZW5ZH35K'):
            self.assertIn('R-ACJBAUWU',self.c.closure(key))
            self.assertNotIn('R-3R3CMHBD',self.c.closure(key))

    def test_bilingual_navigation(self):
        def math_targets(page):
            return [url for url in re.findall(r'\]\(([^)]+)\)', page)
                    if url.startswith(('math/', '../math/', 'https://', 'reader/', '../reader/'))]

        for name in BILINGUAL:
            en, zh = ROOT/name, ROOT/chinese_page(name)
            with self.subTest(page=name):
                a, b = en.read_text(encoding='utf-8'), zh.read_text(encoding='utf-8')
                self.assertIn(']('+zh.name+')', a)
                self.assertIn('[English]('+en.name+')', b)
                self.assertRegex(b, r'[\u3400-\u9fff]')
                self.assertEqual(math_targets(a), math_targets(b))
                ids = r'\b[TQCAR]-[A-Z0-9]{8}\b'
                self.assertEqual(re.findall(ids,a), re.findall(ids,b))

    def test_localized_catalogue_labels(self):
        words = json.loads((ROOT/'tools/zh-CN.json').read_text(encoding='utf-8'))
        page = (ROOT/'RESULTS.zh-CN.md').read_text(encoding='utf-8')
        for h,q in self.c.questions.items():
            label = ' · '.join(words[x] for x in answer_label(q).split(' · '))
            self.assertIn(f'`{h}` · {label}', page)
        for eng,zh in words.items():
            self.assertEqual(re.findall(r'\$[^$]+\$',eng),re.findall(r'\$[^$]+\$',zh))

    def test_new_scope_does_not_reuse_old_translation(self):
        h = 'Q-3H5Q4TPV'
        original = self.c.questions[h]
        words = json.loads((ROOT/'tools/zh-CN.json').read_text(encoding='utf-8'))
        before = words[original['scope']]
        self.assertIn(before, (ROOT/'docs/OPEN-CASES.zh-CN.md').read_text(encoding='utf-8'))
        with patch.dict(original, scope='New statement of the remaining cases.'):
            page = build(self.c)['docs/OPEN-CASES.zh-CN.md']
            self.assertIn(original['scope'],page)
            self.assertNotIn(before,page)

    def test_generated_data(self):
        self.c.sync()
        self.assertGreater(self.c.check_files(),1000)
        text=(ROOT/'reader/assets/data.js').read_text(encoding='utf-8')
        self.assertEqual(self.c.graph(),json.loads(text.removeprefix('const db = ').strip().removesuffix(';')))


class MergeTests(unittest.TestCase):
    def setUp(self):
        self.owner = 'R-11111111'
        self.tag = 'R-22222222'
        self.topic = 'T-33333333'
        self.page = 'math/theory/example.md'
        self.common = {self.page: '# Existing `'+self.topic+'`', self.path('owner'): self.manifest(self.owner)}

    def path(self, name):
        return 'math/results/'+name+'/result.json'

    def manifest(self, tag, *, items=(), inputs=(), topic=None):
        proofs = {'main': {'inputs': [{'id': k, 'use': 'Example.'} for k in inputs]}}
        return json.dumps(dict(id=tag, module=topic or self.topic, proofs=proofs,
                               supporting_results={k: {'proofs': {'main': {'inputs': []}}} for k in items}))

    def compare(self, target, incoming):
        trees = {'base': self.common, 'target': target, 'incoming': incoming}
        with patch('merge_ids.common_bases', return_value=['base']), \
             patch('merge_ids.sources', side_effect=lambda _, key: trees[key].items()):
            check_merge(ROOT, 'target', 'incoming')

    def test_independent_result_and_its_references(self):
        target = dict(self.common)
        target[self.path('established')] = self.manifest(self.tag, items=['X7'])
        target[self.path('first-user')] = self.manifest('R-44444444', inputs=[self.tag])
        incoming = dict(self.common)
        incoming[self.path('draft')] = self.manifest(self.tag, items=['X7'])
        ref = self.tag+'.X7.a:short'
        incoming[self.path('second-user')] = self.manifest('R-55555555', inputs=[ref])
        # Reject candidates occupied on either side, even if absent in the other tree.
        with patch('model.secrets.choice', side_effect='4'*8+'5'*8+'6'*8), self.assertRaises(ValueError) as error:
            self.compare(target, incoming)
        message = str(error.exception)
        self.assertIn('Target: '+self.path('established'), message)
        self.assertIn('Incoming: '+self.path('draft'), message)
        self.assertIn('R-55555555 uses '+ref, message)
        self.assertNotIn('R-44444444 uses', message)
        self.assertEqual(message.count('Candidate for'), 1)
        new = 'R-66666666'
        self.assertIn(new, message)
        incoming[self.path('draft')] = self.manifest(new, items=['X7'])
        incoming[self.path('second-user')] = self.manifest('R-55555555', inputs=[new+'.X7.a:short'])
        self.compare(target, incoming)
        self.assertEqual(json.loads(target[self.path('first-user')])['proofs']['main']['inputs'][0]['id'], self.tag)

    def test_shared_ancestor_and_independent_local_ids(self):
        left = dict(self.common)
        left[self.path('owner')] = self.manifest(self.owner, items=['X7','Y8'])
        right = {self.path('renamed'): self.manifest(self.owner, items=['Z9']),
                 'math/theory/moved.md': '# New title `'+self.topic+'`',
                 self.path('other'): self.manifest(self.tag, items=['X7'])}
        self.compare(left, right)
        right[self.path('renamed')] = self.manifest(self.owner, items=['X7','Z9'])
        with patch('model.secrets.choice', side_effect='Y8Z9A1'), self.assertRaises(ValueError) as error:
            self.compare(left, right)
        self.assertIn(self.owner+'.X7', str(error.exception))
        self.assertIn(self.owner+'.A1', str(error.exception))
        self.assertNotIn(self.tag+'.X7', str(error.exception))

    def test_same_path_and_same_text_still_need_resolution(self):
        key = 'Q-33333333'
        branch = dict(self.common)
        branch['math/public-questions/second.md'] = '# Question `'+key+'`'
        record = json.loads(branch[self.path('owner')])
        record['also_answers'] = [key]
        branch[self.path('owner')] = json.dumps(record)
        with self.assertRaises(ValueError) as error:
            self.compare(branch, branch.copy())
        self.assertIn('Incoming reference: '+self.owner, str(error.exception))
        self.assertIn(key, str(error.exception))
        self.assertNotIn(self.topic, str(error.exception))

    def test_git_sources_without_generated_indexes(self):
        # Real Git tree objects in a disposable directory, without commits or branches.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(['git', *args], cwd=root, encoding='utf-8').strip()
            git('init', '-q')
            def tree(files):
                for name, text in files.items():
                    path = root/name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text, encoding='utf-8', newline='\n')
                git('add', '--', *files)
                return git('write-tree')
            base = tree(self.common)
            path = self.path('second')
            left = tree({path: self.manifest(self.tag)})
            right = tree({path: self.manifest(self.tag, items=['X7'])})
            self.assertEqual(registrations(sources(root, right))[self.tag+'.X7'], path)
            with patch('merge_ids.common_bases', return_value=[base]):
                with self.assertRaisesRegex(ValueError, self.tag):
                    check_merge(root, left, right)
            self.assertEqual(git('write-tree'), right)
            c = unittest.mock.Mock(root=root, pages={self.topic: 'Moved'}, proofs={self.owner: [], self.tag: []})
            changes(c, left)
            with self.assertRaisesRegex(ValueError, self.tag+r'\.X7'):
                changes(c, right)
            c.pages.clear()
            with self.assertRaisesRegex(ValueError, self.topic):
                changes(c, base)

    def test_reject_ambiguous_inputs(self):
        with self.assertRaisesRegex(ValueError, 'Duplicate ID'):
            registrations([*self.common.items(), (self.path('second'), self.manifest(self.owner))])
        with self.assertRaisesRegex(ValueError, 'full commit hash'):
            check_merge(ROOT, 'main', 'a'*40)
        with patch('merge_ids.subprocess.run', return_value=subprocess.CompletedProcess([], 1, '')):
            with self.assertRaisesRegex(ValueError, 'common ancestor'):
                check_merge(ROOT, 'a'*40, 'b'*40)


class EditingTests(unittest.TestCase):
    def test_auxiliary_cannot_hide_an_answer_or_an_unused_result(self):
        for key, message in [('R-9K5IEK0W', 'question answer'), ('R-6L69JYXP', 'Unused auxiliary')]:
            path = self.root/self.paths.folder(key)/'result.json'
            original = path.read_text(encoding='utf-8')
            path.write_text(json.dumps(dict(json.loads(original), auxiliary=True)), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, message):
                Catalogue(self.root)
            path.write_text(original, encoding='utf-8')

    def test_chinese_exception_is_limited_to_guides(self):
        page = self.root/'docs/READING-GUIDE.md'
        page.write_text(page.read_text(encoding='utf-8')+'\n\u4e2d\u6587\n', encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Non-English content'):
            Catalogue(self.root).check_files()

    @classmethod
    def setUpClass(cls):
        catalogue = Catalogue()
        cls.paths = catalogue.paths
        cls.topic_paths = catalogue.topic_paths

    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)/'sample'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','__pycache__'))

    def create(self, action, key, name=None):
        with contextlib.redirect_stdout(io.StringIO()):
            scaffold(Catalogue(self.root),action,key,name)

    def complete(self, path):
        path.write_text(path.read_text(encoding='utf-8').replace('**Claim**\n','**Claim** Statement.\n')
                        .replace('**Argument**\n','**Argument** Reasoning.\n')
                        .replace('**Warning** Do not cite. Incomplete proof.\n\n',''), encoding='utf-8', newline='\n')

    def test_question_links_are_checked(self):
        path=self.root/self.paths.folder('R-0APNVLRS')/'result.json'
        data=json.loads(path.read_text(encoding='utf-8'))
        for extra in ('Q-K73UTKC3', [], [1], ['T-FHXHTAH9'], ['Q-'+'0'*8], ['Q-X0WZZD8H'], ['Q-K73UTKC3']*2):
            path.write_text(json.dumps(dict(data,also_answers=extra)), encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,'additional public questions|Duplicate question'):
                Catalogue(self.root)
        path.write_text(json.dumps(dict(data,module='T-FHXHTAH9',also_answers=['Q-X0WZZD8H'])), encoding='utf-8', newline='\n')
        self.assertEqual(Catalogue(self.root).topics_for('R-0APNVLRS'),['T-FHXHTAH9','Q-X0WZZD8H'])
        path.write_text(json.dumps(data), encoding='utf-8', newline='\n')
        page=self.root/self.topic_paths['Q-K73UTKC3']
        page.write_text(page.read_text(encoding='utf-8').replace('2403.08620v2','2403.08620v1'), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Missing question reference Q-K73UTKC3'):
            Catalogue(self.root)

    def test_separate_question_withdrawal(self):
        proof=self.root/self.paths.proof_link('R-HOWHTXXS')
        proof.write_text(proof.read_text(encoding='utf-8').replace('**Argument**',
                         '**Warning** Do not cite. Test.\n\n**Argument**'), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'no active proof for Q-K73UTKC3'):
            Catalogue(self.root)
        page=self.root/self.topic_paths['Q-K73UTKC3']
        page.write_text(re.sub(r'\*\*Completion\*\* .*','**Completion** Open',page.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        self.assertFalse(c.nodes['R-0APNVLRS']['stopped'])
        self.assertEqual(answer_label(c.questions['Q-X0WZZD8H']),'Complete · Proved')
        self.assertNotIn('R-0APNVLRS',c.impact('R-HOWHTXXS'))

    def test_shared_result_withdrawal(self):
        # Create a shared result in this fixture instead of coupling the two real answers.
        path=self.root/self.paths.folder('R-HOWHTXXS')/'result.json'
        data=json.loads(path.read_text(encoding='utf-8'))
        path.write_text(json.dumps(dict(data,module='T-445XMJ68')), encoding='utf-8', newline='\n')
        path=self.root/self.paths.folder('R-0APNVLRS')/'result.json'
        path.write_text(json.dumps(dict(json.loads(path.read_text(encoding='utf-8')),also_answers=['Q-K73UTKC3'])), encoding='utf-8', newline='\n')
        proof=self.root/self.paths.proof_link('R-0APNVLRS')
        proof.write_text(proof.read_text(encoding='utf-8').replace('**Argument**',
                         '**Warning** Do not cite. Test.\n\n**Argument**'), encoding='utf-8', newline='\n')
        for h in (k for k in self.topic_paths if k in ('Q-X0WZZD8H','Q-K73UTKC3')):
            with self.assertRaisesRegex(ValueError,'no active proof for '+h):
                Catalogue(self.root)
            page=self.root/self.topic_paths[h]
            page.write_text(re.sub(r'\*\*Completion\*\* .*','**Completion** Open',page.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        self.assertTrue(all(c.questions[h]['completion']=='Open' for h in c.topics_for('R-0APNVLRS')))

    def test_internal_proof_and_exact_users(self):
        tag='R-N1THKI5I'
        with patch('model.secrets.choice',side_effect='A1X7'):
            self.assertEqual(next_item(Catalogue(self.root),tag),tag+'.A1')
            self.create('supporting-result',tag)
        code=tag+'.X7'
        self.complete(self.root/self.paths.claim_link(code))
        self.complete(self.root/self.paths.proof_link(code))
        self.create('proof',code,'geometric')
        alt=code+':geometric'
        self.complete(self.root/self.paths.proof_link(alt))
        manifest=self.root/self.paths.folder(tag)/'result.json'
        data=json.loads(manifest.read_text(encoding='utf-8'))
        data['supporting_results'][code.split('.')[1]]['proofs']['geometric']['inputs']=[{'id':'R-IU8G4KXR.a','use':'Only a.'}]
        data['proofs']['main']['inputs']=[{'id':alt,'use':'Only this proof.'}]
        manifest.write_text(json.dumps(data), encoding='utf-8', newline='\n')
        other=self.root/self.paths.folder('R-ZXWOD1SB')/'result.json'
        data=json.loads(other.read_text(encoding='utf-8'))
        data['proofs']['main']['inputs']=[{'id':code,'use':'Only this supporting result.'}]
        other.write_text(json.dumps(data), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        self.assertEqual(order(c.nodes,tag)[0],['R-IU8G4KXR.a',alt,tag])
        self.assertEqual(order(c.nodes,'R-ZXWOD1SB')[0],[code,'R-ZXWOD1SB'])
        self.assertNotIn(tag,c.closure(code))
        self.assertNotIn(tag,c.impact(code))
        self.assertIn(tag,c.impact(alt))
        self.assertNotIn('R-ZXWOD1SB',c.impact(alt))
        c.sync(write=True)
        c.check_files()
        listed=[k for tags in c.graph()['results'].values() for k in tags]
        self.assertNotIn(code,listed)
        self.assertNotIn(alt,listed)
        child=self.root/self.paths.folder(code)/'PROOF-ORDER.md'
        heading=f'## [Title](README.md) `{alt}`\n'
        self.assertIn(heading,child.read_text(encoding='utf-8'))
        self.assertNotIn(heading,(self.root/self.paths.route_path(tag)).read_text(encoding='utf-8'))
        self.assertIn(f'[Title](supporting-results/I-X7/README.md) `{code}`',
                      (self.root/self.paths.claim_link(tag)).read_text(encoding='utf-8'))
        self.assertEqual(self.paths.route_link(alt),self.paths.folder(code)+'/PROOF-ORDER.md#'+anchor(alt))
        Catalogue(self.root).sync()

    def test_alternative_joint_proof(self):
        self.create('proof','R-9K5IEK0W','direct')
        alt='R-9K5IEK0W:direct'
        self.complete(self.root/self.paths.proof_link(alt))
        c=Catalogue(self.root)
        self.assertEqual(order(c.nodes,alt)[0],['R-9K5IEK0W.'+x+':direct' for x in 'abcd'])
        self.assertNotIn('R-IU8G4KXR.a',c.closure(alt))
        self.assertEqual(c.graph()['results']['Q-P25SDCQ0'].count('R-9K5IEK0W'),1)
        self.assertNotIn(alt,c.graph()['results']['Q-P25SDCQ0'])
        c.sync(write=True)
        c.check_files()
        index=(self.root/'RESULTS.md').read_text(encoding='utf-8')
        routes=(self.root/self.paths.route_path('R-9K5IEK0W')).read_text(encoding='utf-8')
        self.assertIn('[Proof route]('+self.paths.route_path('R-9K5IEK0W')+')',index)
        title=c.nodes['R-9K5IEK0W.a']['title']
        self.assertIn(f'<a name="r-9k5iek0w-a-proof-direct"></a>\n\n## [{title}](README.md#part-a) `R-9K5IEK0W.a:direct`\n',routes)
        self.assertIn('[2 proofs]('+self.paths.claim_link('R-9K5IEK0W')+'#proofs)',index)
        self.assertEqual(index.count(']('+self.paths.claim_link('R-9K5IEK0W')+') `R-9K5IEK0W`'),1)
        statement=(self.root/self.paths.claim_link('R-9K5IEK0W')).read_text(encoding='utf-8')
        for name in ('main', 'direct'):
            self.assertIn(f'[{name}](proofs/{name}.md)',statement)

    def test_missing_part_and_invalid_warning(self):
        path=self.root/self.paths.proof_link('R-9K5IEK0W')
        text=path.read_text(encoding='utf-8')
        path.write_text(text.replace('## Part a','## Part z'), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Part order'):
            Catalogue(self.root)
        for field in ('**Warning** Do not cite.', '**Extra** Unexpected.'):
            path.write_text(text.replace('<!-- inputs -->',field+'\n\n<!-- inputs -->',1), encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,'Expected Do not cite|unexpected proof field'):
                Catalogue(self.root)

    def test_suspending_one_proof_preserves_alternatives(self):
        self.create('proof','R-1BGPYUF3','direct')
        path=self.root/self.paths.proof_link('R-1BGPYUF3:direct')
        self.complete(path)
        main=self.root/self.paths.proof_link('R-1BGPYUF3')
        main.write_text(main.read_text(encoding='utf-8').replace('<!-- inputs -->','**Warning** Do not cite. Gap in estimate.\n\n<!-- inputs -->',1), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        self.assertTrue(c.nodes['R-1BGPYUF3']['stopped'])
        self.assertFalse(c.nodes['R-1BGPYUF3:direct']['stopped'])
        self.assertNotIn('R-1BGPYUF3',c.cautions('R-1BGPYUF3:direct'))
        c.sync(write=True)
        c.check_files()
        self.assertIn('Gap in estimate.',(self.root/self.paths.route_path('R-1BGPYUF3')).read_text(encoding='utf-8'))

    def test_completion_source_and_sync(self):
        path=self.root/self.topic_paths['Q-3H5Q4TPV']
        original=path.read_text(encoding='utf-8')
        line=re.search(r'^\*\*Completion\*\* .+$',original,re.M)[0]
        for bad in ('', '**Completion** Unknown', '**Completion** partial', line+'\n'+line):
            path.write_text(original.replace(line,bad), encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,'completion Q-3H5Q4TPV'):
                Catalogue(self.root)
        for state in ('Partial','Conditional','Complete','Strengthened'):
            path.write_text(original.replace(line,'**Completion** '+state), encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,'Missing conclusion Q-3H5Q4TPV'):
                Catalogue(self.root)
        for label in ('Open','Partial · Affirmative','Conditional · Affirmative','Complete · Proved','Strengthened · Disproved'):
            state=label.split(' · ')[0]
            path.write_text(original.replace(line,'**Completion** '+label), encoding='utf-8', newline='\n')
            c=Catalogue(self.root)
            c.sync(write=True)
            index=(self.root/'RESULTS.md').read_text(encoding='utf-8')
            h='Q-3H5Q4TPV'
            self.assertEqual(index.count(f'- [**{c.pages[h]}**]({c.topic_paths[h]}) `{h}` · {label}\\\n'),1)
            cases=(self.root/'docs/OPEN-CASES.md').read_text(encoding='utf-8')
            self.assertEqual(cases.count(f'- [**{c.pages[h]}**](../{c.topic_paths[h]}) `{h}` · '),
                             int(state in ('Open','Partial','Conditional')))
            data=(self.root/'reader/assets/data.js').read_text(encoding='utf-8').removeprefix('const db = ').strip().removesuffix(';')
            self.assertEqual(json.loads(data)['questions']['Q-3H5Q4TPV']['completion'],state)
            self.assertEqual(json.loads(data)['questions']['Q-3H5Q4TPV']['label'],label)
            self.assertEqual(path.read_text(encoding='utf-8'),original.replace(line,'**Completion** '+label))

    def test_conclusion_views(self):
        h='Q-P25SDCQ0'
        page=self.root/self.topic_paths[h]
        source=re.search(r'^\*\*Source\*\* .+$',page.read_text(encoding='utf-8'),re.M)[0]
        header=f'# Fixture `{h}`\n\n**MSC 2020** · Primary: `14J45`\n\n**Question** Example?\n\n{source}\n\n'
        tail='\n\n**Answer and scope** In the stated range.\n\n'
        contents='<!-- contents -->\n<!-- /contents -->\n'
        for label in ('Open · Affirmative','Partial · Unknown','Complete · Affirmative · Negative',
                      'Partial · Proved','Conditional · Disproved'):
            with self.assertRaisesRegex(ValueError,'Invalid conclusion'):
                read_question(h,header+'**Completion** '+label+tail,self.paths)
        line='**Completion** Partial · Affirmative'
        page.write_text(header+line+tail+contents, encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        c.sync(write=True)
        self.assertIn(f'- [**Fixture**]({c.topic_paths[h]}) `{h}` · Partial · Affirmative\\\n',
                      (self.root/'RESULTS.md').read_text(encoding='utf-8'))
        self.assertIn(line,page.read_text(encoding='utf-8'))
        self.assertEqual(c.graph()['questions'][h]['conclusions'],['Affirmative'])
        self.assertIn(h,(self.root/'docs/OPEN-CASES.md').read_text(encoding='utf-8'))

        tag=c.modules[h][0]
        dest=self.paths.claim_link(tag).removeprefix('math/')
        result=f'[{tag}](../{dest}).'
        block='<!-- completion -->\n<!-- /completion -->'
        a=f'## {h}.a\n\n**Question** First?\n\n**Completion** Complete · Affirmative\n\n**Answer and scope** Yes. {result}\n\n'
        b=f'## {h}.b\n\n**Question** Second?\n\n**Completion** Open\n\n**Answer and scope** Unsettled.\n\n'
        for broken in (a+a,a,b+a.replace(h+'.a',h+'.A'),b+a.replace(result,''),b+a.replace(' · Affirmative','')):
            with self.assertRaises(ValueError):
                read_question(h,header+block+tail+broken,self.paths)
        page.write_text(header+block+tail+a+b+contents, encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        c.sync(write=True)
        self.assertIn(line,page.read_text(encoding='utf-8'))
        self.assertEqual(c.questions[h]['parts'][0]['results'],[tag])
        page.write_text(page.read_text(encoding='utf-8').replace('**Completion** Open','**Completion** Complete · Negative')
                        .replace('Unsettled.','No. '+result), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        with self.assertRaisesRegex(ValueError,'Run sync'):
            c.sync()
        c.sync(write=True)
        c.check_files()
        self.assertIn('**Completion** Complete · Mixed',page.read_text(encoding='utf-8'))
        self.assertNotIn(f'`{h}`',(self.root/'docs/OPEN-CASES.md').read_text(encoding='utf-8'))
        self.assertIn(f'- [**Fixture**]({c.topic_paths[h]}) `{h}` · Complete · Mixed\\\n',
                      (self.root/'RESULTS.md').read_text(encoding='utf-8'))
        data=(self.root/'reader/assets/data.js').read_text(encoding='utf-8').removeprefix('const db = ').strip().removesuffix(';')
        self.assertEqual(json.loads(data)['questions'][h]['conclusions'],['Mixed'])
        Catalogue(self.root).sync()

    def test_limitations_follow_proofs(self):
        self.create('proof','R-NAVOD6CC','separate')
        path=self.root/self.paths.proof_link('R-NAVOD6CC:separate')
        self.complete(path)
        page=self.root/'docs/OPEN-CASES.md'
        text=path.read_text(encoding='utf-8').replace('<!-- inputs -->','**Scope** Only on a compact set.\n\n<!-- inputs -->',1)
        path.write_text(text, encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        c.sync(write=True)
        key='R-NAVOD6CC:separate'
        self.assertIn(f'  - [{c.nodes[key]["title"]}](../{self.paths.proof_link(key)}) `{key}` — Only on a compact set.',page.read_text(encoding='utf-8'))
        path.write_text(text.replace('<!-- inputs -->','**Warning** Do not cite. Counterexample.\n\n<!-- inputs -->',1), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        c.sync(write=True)
        c.check_files()
        self.assertNotIn('Only on a compact set.',page.read_text(encoding='utf-8'))
        self.assertNotIn('`R-NAVOD6CC:separate`',page.read_text(encoding='utf-8'))
        self.assertIn('](../'+self.paths.proof_link('R-NAVOD6CC')+') `R-NAVOD6CC` — ',page.read_text(encoding='utf-8'))
        page.write_text(page.read_text(encoding='utf-8')+'Stale entry.\n', encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Run sync for docs/OPEN-CASES.md'):
            c.sync()

    def test_suspended_answer(self):
        page=self.root/self.topic_paths['Q-86JYXKZ0']
        text=re.sub(r'(?m)^\*\*Completion\*\* .+$','**Completion** Complete · Disproved',page.read_text(encoding='utf-8'))
        page.write_text(text, encoding='utf-8', newline='\n')
        path=self.root/self.paths.proof_link('R-1BGPYUF3')
        path.write_text(path.read_text(encoding='utf-8').replace('<!-- inputs -->','**Warning** Do not cite. Gap in estimate.\n\n<!-- inputs -->',1), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'no active proof for Q-86JYXKZ0'):
            Catalogue(self.root)
        page.write_text(text.replace('**Completion** Complete · Disproved','**Completion** Open'), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        self.assertEqual(c.questions['Q-86JYXKZ0']['completion'],'Open')
        c.sync(write=True)
        self.assertIn('Do not cite',(self.root/self.paths.route_path('R-1BGPYUF3')).read_text(encoding='utf-8'))
        words = json.loads((self.root/'tools/zh-CN.json').read_text(encoding='utf-8'))
        for f in ['RESULTS.zh-CN.md','docs/REFERENCES.zh-CN.md']:
            self.assertTrue(any('R-1BGPYUF3' in line and words['Do not cite'] in line
                                for line in (self.root/f).read_text(encoding='utf-8').splitlines()), f)

    def test_move_topics_without_changing_identity(self):
        before=Catalogue(self.root)
        for h in ('T-25G0W81X','Q-K73UTKC3','C-IASDYZ5X','A-Q7AB76B6'):
            path=self.root/before.topic_paths[h]
            path.rename(path.with_name('z-renamed-topic.md'))
        after=Catalogue(self.root)
        self.assertEqual(list(before.pages),list(after.pages))
        self.assertEqual(list(before.questions),list(after.questions))
        self.assertEqual(before.graph(),after.graph())
        self.assertEqual(before.manifests,after.manifests)
        with self.assertRaisesRegex(ValueError,'Run sync'):
            after.sync()
        after.sync(write=True)
        after.check_files()
        after.sync()
        for h in ('T-25G0W81X','Q-K73UTKC3','C-IASDYZ5X','A-Q7AB76B6'):
            self.assertTrue(after.topic_paths[h].endswith('/z-renamed-topic.md'))
            self.assertIn(']('+after.topic_paths[h]+')',(self.root/'RESULTS.md').read_text(encoding='utf-8'))
            self.assertNotEqual(before.topic_paths[h],after.topic_paths[h])

    def test_subject_inheritance_is_not_question_membership(self):
        key='R-JL1DNI6J'
        c=Catalogue(self.root)
        home,other=c.topics_for(key)
        source=self.root/c.topic_paths[other]
        source.write_text(re.sub(r'(?m)^\*\*MSC 2020\*\* .*$',
                                 '**MSC 2020** · Primary: `11G50`',source.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
        changed=Catalogue(self.root)
        self.assertEqual(changed.msc_for(key),c.msc_for(key))
        self.assertEqual(changed.topic_msc[other],['11G50'])
        self.assertNotIn('11G50',changed.msc_for(key))
        claim=self.root/c.paths.claim_link(key)
        original=claim.read_text(encoding='utf-8')
        for field in ('Primary: `05D15`','Secondary: `'+c.topic_msc[home][0]+'`'):
            claim.write_text(original.replace('**Claim**','**MSC 2020** · '+field+'\n\n**Claim**',1), encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,'MSC'):
                Catalogue(self.root)
        claim.write_text(original.replace('**Claim**','**MSC 2020** · Secondary: `05D15`\n\n**Claim**',1), encoding='utf-8', newline='\n')
        new=Catalogue(self.root)
        self.assertEqual(new.msc_for(key),c.msc_for(key)+['05D15'])
        self.assertEqual(new.nodes,c.nodes)
        self.assertEqual(new.topic_msc[home],c.topic_msc[home])
        self.assertEqual(new.impact(key),c.impact(key))
        new.sync(write=True)
        new.check_files()
        Catalogue(self.root).sync()

    def test_portable_checkout(self):
        moved = self.root.with_name('Miri \u6570\u5b66 #1')
        self.root.rename(moved)
        path = moved/'RESULTS.zh-CN.md'
        before = path.read_bytes()
        source = moved/self.topic_paths['Q-K73UTKC3']
        source.write_bytes(source.read_bytes().replace(b'\n', b'\r\n'))
        path.unlink()
        c = Catalogue(moved)
        c.sync(write=True)
        self.assertEqual(path.read_bytes(), before)
        self.assertNotIn(b'\r', before)
        c.check_files()
        with self.assertRaisesRegex(ValueError, 'Invalid or used proof name'):
            scaffold(c, 'proof', 'R-N1THKI5I', 'com1')
        home = moved/'README.md'
        home.write_text(home.read_text(encoding='utf-8').replace('](RESULTS.md)', '](results.md)'), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError, 'broken target'):
            c.check_files()

    def test_topic_identity_constraints(self):
        page=self.root/self.topic_paths['Q-K73UTKC3']
        original=page.read_text(encoding='utf-8')
        duplicate=page.with_name('duplicate-topic.md')
        duplicate.write_text(original, encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Duplicate topic ID Q-K73UTKC3'):
            Catalogue(self.root)
        duplicate.unlink()
        for bad,message in [('T-'+'A'*8,'Wrong topic directory'),('Q-'+'0'*8,'Invalid topic heading'),
                            ('missing','Invalid topic heading')]:
            page.write_text(original.replace('Q-K73UTKC3',bad,1), encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,message):
                Catalogue(self.root)
        page.write_text(original, encoding='utf-8', newline='\n')
        for name in ('Not-lowercase.md','bad--name.md','bad.name.md'):
            invalid=page.with_name(name)
            page.rename(invalid)
            with self.assertRaisesRegex(ValueError,'Invalid topic filename'):
                Catalogue(self.root)
            invalid.rename(page)

    def test_result_requires_descriptive_folder(self):
        topic = 'T-FHXHTAH9'
        cmd = [sys.executable, '-B', 'tools/miri.py', 'result', topic]
        results = self.root/'math/results'
        before = set(results.iterdir())
        for name in (None, '', 'R-12345678', 'r-12345678', '../escape', 'aux', 'a--b', 'optimal-valuations'):
            with self.subTest(folder=name):
                args = [] if name is None else ['--folder', name]
                run = subprocess.run(cmd+args, cwd=self.root, capture_output=True, encoding='utf-8')
                self.assertNotEqual(run.returncode, 0)
                self.assertRegex(run.stderr, '--folder|Duplicate result directory')
                self.assertEqual(set(results.iterdir()), before)
        with self.assertRaisesRegex(ValueError, '--folder'):
            scaffold(Catalogue(self.root), 'result', topic)
        self.assertFalse((self.root/'math/escape').exists())
        self.assertEqual(set(results.iterdir()), before)
        Catalogue(self.root).sync()

    def test_new_topic_and_result(self):
        code=allocate('T',Catalogue(self.root).pages)
        path=self.root/'math/theory/new-topic.md'
        path.write_text(f'# Fixture `{code}`\n\n**MSC 2020** · Primary: `14C20`\n\n<!-- contents -->\n<!-- /contents -->\n', encoding='utf-8', newline='\n')
        before=Catalogue(self.root,starting_topic=code)
        subprocess.check_output([sys.executable, '-B', 'tools/miri.py', 'result', code,
                                 '--folder', 'first-example'], cwd=self.root)
        with self.assertRaises(ValueError):
            Catalogue(self.root)
        folders={p.name for p in (self.root/'math/results').iterdir()}
        self.assertEqual(folders-set(before.paths.ids), {'first-example'})
        directory=self.root/'math/results/first-example'
        tag=json.loads((directory/'result.json').read_text(encoding='utf-8'))['id']
        self.assertRegex(tag,'^'+TAG+'$')
        self.complete(directory/'README.md')
        self.complete(directory/'proofs/main.md')
        c=Catalogue(self.root)
        c.sync(write=True)
        c.check_files()
        self.assertEqual(c.modules[code],[tag])

    def test_named_directory_and_move(self):
        subprocess.check_output([sys.executable, '-B', 'tools/miri.py', 'result', 'T-FHXHTAH9',
                                 '--folder', 'example-limit'], cwd=self.root)
        directory=self.root/'math/results/example-limit'
        tag=json.loads((directory/'result.json').read_text(encoding='utf-8'))['id']
        self.complete(directory/'README.md')
        self.complete(directory/'proofs/main.md')
        self.create('proof',tag,'direct')
        self.complete(directory/'proofs/direct.md')
        self.create('supporting-result',tag)
        suffix,=json.loads((directory/'result.json').read_text(encoding='utf-8'))['supporting_results']
        self.assertRegex(suffix,r'^(?!00)[A-Z0-9]{2}$')
        item=directory/'supporting-results'/('I-'+suffix)
        self.complete(item/'README.md')
        self.complete(item/'proofs/main.md')
        user=self.root/self.paths.folder('R-ZXWOD1SB')/'result.json'
        data=json.loads(user.read_text(encoding='utf-8'))
        data['proofs']['main']['inputs']=[{'id':tag+':direct','use':'Apply the direct argument.'}]
        user.write_text(json.dumps(data), encoding='utf-8', newline='\n')
        first=Catalogue(self.root)
        first.sync(write=True)
        first.check_files()
        self.assertEqual(first.paths.ids['example-limit'],tag)
        self.assertIn('R-ZXWOD1SB',first.impact(tag+':direct'))
        directory.rename(directory.with_name('another-name'))
        second=Catalogue(self.root)
        self.assertEqual(first.modules,second.modules)
        self.assertEqual(first.manifests,second.manifests)
        self.assertEqual(first.impact(tag+':direct'),second.impact(tag+':direct'))
        self.assertEqual(first.paths.folder(tag),'math/results/example-limit')
        self.assertEqual(second.paths.folder(tag),'math/results/another-name')
        self.assertEqual(second.nodes[tag+':direct']['link'],'../math/results/another-name/proofs/direct.md')
        self.assertIn('another-name/supporting-results/I-'+suffix+'/',second.nodes[tag+'.'+suffix]['statement'])
        second.sync(write=True)
        second.check_files()
        self.assertIn('math/results/another-name/README.md',(self.root/'RESULTS.md').read_text(encoding='utf-8'))
        self.assertIn('another-name/proofs/direct.md',(self.root/self.paths.proof_link('R-ZXWOD1SB')).read_text(encoding='utf-8'))
        self.assertNotIn('example-limit/',(self.root/'reader/assets/data.js').read_text(encoding='utf-8'))
        Catalogue(self.root).sync()

    def test_duplicate_manifest_id(self):
        source=self.root/self.paths.folder('R-9K5IEK0W')
        shutil.copytree(source,source.with_name('second-copy'))
        with self.assertRaisesRegex(ValueError,'Duplicate result ID R-9K5IEK0W'):
            Catalogue(self.root)

    def test_title_changes_preserve_identity(self):
        tag='R-9K5IEK0W'
        claim=self.root/self.paths.claim_link(tag)
        body=claim.read_text(encoding='utf-8').partition('\n')[2]
        for first in ('# Title',f'# {tag} · Title','# Title `R-IU8G4KXR`'):
            claim.write_text(first+'\n'+body, encoding='utf-8', newline='\n')
            with self.assertRaisesRegex(ValueError,'Invalid title'):
                Catalogue(self.root)
        title='New title · a second clause'
        claim.write_text(f'# {title} `{tag}`\n'+body, encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        self.assertEqual(c.nodes[tag]['title'],title)
        c.sync(write=True)
        c.check_files()
        route=(self.root/self.paths.route_path(tag)).read_text(encoding='utf-8')
        self.assertIn(f'<a name="{anchor(tag)}"></a>\n\n## [{title}](README.md) `{tag}`',route)
        proof=self.root/self.paths.proof_link(tag)
        proof.write_text(proof.read_text(encoding='utf-8').replace(f'`{tag}`',f'`{tag}:other`',1), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Incorrect proof heading'):
            Catalogue(self.root)

    def test_update_in_place(self):
        path=self.root/self.paths.claim_link('R-N1THKI5I')
        path.write_text(path.read_text(encoding='utf-8').replace('**Claim**','**Claim** Changed.',1), encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        with self.assertRaisesRegex(ValueError,'Run sync'):
            c.sync()
        c.sync(write=True)
        Catalogue(self.root).sync()

    def test_withdrawal_requires_follow_up(self):
        path=self.root/self.paths.proof_link('R-B1MF01HU')
        path.write_text(path.read_text(encoding='utf-8').replace('<!-- inputs -->','**Warning** Do not cite. Gap in estimate.\n\n<!-- inputs -->',1), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'suspended proof'):
            Catalogue(self.root)

    def test_attachments_and_unregistered_files(self):
        directory=self.root/self.paths.folder('R-N1THKI5I')
        path=directory/'result.json'
        data=json.loads(path.read_text(encoding='utf-8'))
        data['files']=['Proof.lean']
        path.write_text(json.dumps(data), encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Missing attachment'):
            Catalogue(self.root)
        (directory/'Proof.lean').write_text('-- test fixture', encoding='utf-8', newline='\n')
        c=Catalogue(self.root)
        c.sync(write=True)
        c.check_files()
        (directory/'scratch.md').write_text('', encoding='utf-8', newline='\n')
        with self.assertRaisesRegex(ValueError,'Unexpected repository file'):
            c.check_files()


if __name__=='__main__':
    unittest.main()
