(async () => {
  'use strict';
  if (typeof db === 'undefined' || !db.nodes) return;
  const { modules, questions, nodes, categories, results, msc } = db;
  const keys = Object.keys(nodes);
  if (!keys.length || !categories || !results) return;

  const $ = id => document.getElementById(id);
  const has = key => Object.hasOwn(nodes, key);
  const claimId = key => nodes[key].claimId || key.split(':')[0];
  const proofName = key => nodes[key].proof || key.split(':')[1] || 'main';
  const home = Object.keys(categories)[0];
  let collection = home;
  const answerLabel = q => q.label || q.completion;
  const alternatives = new Map(), byResult = new Map();
  const owner = key => claimId(key).split('.')[0];
  const resultCodes = key => msc.results[owner(key)];
  // A shared result appears under the subject of the question while browsing
  // that question, but its own classification always comes from its home.
  const browseCodes = (key, topic) => topic === nodes[key].module ? resultCodes(key) : msc.topics[topic];
  for (const code of Object.keys(msc.labels).sort()) {
    const indent = code.length === 2 ? '' : code.length === 3 ? '  ' : '    ';
    $('msc').add(new Option(`${indent}${code} · ${msc.labels[code]}`, code));
  }
  const index = new Map(), topicIndex = new Map(), memberships = new Map();
  for (const [id, tags] of Object.entries(results)) {
    const q = questions[id];
    topicIndex.set(id, [id, modules[id], q?.text, q && answerLabel(q), ...(q?.conclusions || []),
      q?.scope, q?.source?.label, ...(q?.parts || []).flatMap(p =>
        [p.id, p.text, answerLabel(p), ...(p.conclusions || []), p.scope])
    ].join(' ').toLowerCase());
    for (const tag of tags) {
      if (!memberships.has(tag)) memberships.set(tag, []);
      memberships.get(tag).push(id);
    }
  }
  // Shared lemmas have a home and a stable link, not an independent catalogue entry.
  const topicsFor = key => memberships.get(owner(key)) || [nodes[key].module];
  const context = (key, id) => topicsFor(key).includes(id) ? id : nodes[key].module;
  // Bare proof hashes stay stable. An optional question selects its own answer and label.
  const target = (key, id) => context(key, id) === nodes[key].module ? key : key + '/' + id;
  for (const key of keys) {
    const n = nodes[key], id = claimId(key);
    const tag = owner(key);
    if (!byResult.has(tag)) byResult.set(tag, []);
    byResult.get(tag).push(key);
    if (!alternatives.has(id)) alternatives.set(id, []);
    alternatives.get(id).push(key);
    index.set(key, [key, id, proofName(key), n.title, n.claim, ...(n.refs || []).map(ref => ref.label)]
      .join(' ').toLowerCase());
  }
  let selected, activeTopic, fullRoute;
  const accepted = new Set();

  function el(tag, text = '', cls = '') {
    const item = document.createElement(tag);
    item.className = cls;
    item.textContent = text;
    return item;
  }

  function button(text, action, cls) {
    const b = el('button', text, cls);
    b.type = 'button';
    b.onclick = action;
    return b;
  }

  function link(label, url, local = false) {
    // Document links stay relative to index.html. References are public web URLs.
    const valid = local ? !/^(?:[a-z][\w+.-]*:|[\\/])/i.test(url) : /^https?:\/\//i.test(url);
    if (!url || !valid || /[\t\r\n]|^\s/.test(url)) return el('span', label);
    const a = el('a', label);
    a.setAttribute('href', url);
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    return a;
  }

  function fileLinks(container, n, statement = true, proof = true) {
    container.replaceChildren();
    if (statement && n.statement) container.append(link('Statement file', n.statement, true));
    if (proof && n.link) container.append(link('Proof file', n.link, true));
  }

  // Decode the local build once. Only pre-rendered entries supply markup;
  // graph text and missing formulas are always inserted as plain text.
  async function loadMath() {
    if (typeof packedMath === 'undefined' || !window.DecompressionStream) return new Map();
    const bytes = Uint8Array.from(atob(packedMath), ch => ch.charCodeAt(0));
    const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    return new Map(await new Response(stream).json());
  }
  const formulas = await loadMath().catch(() => new Map());
  const widths = new ResizeObserver(entries => {
    const wraps = new Set(entries.map(({target}) => target.closest('.mathwrap')));
    for (const wrap of wraps) {
      if (!wrap?.isConnected || !wrap.clientWidth) continue;
      // Observe both the available column and the formula: local fonts
      // can finish loading after the first layout pass.
      // A glyph can overhang its box by a pixel or two without the
      // formula itself exceeding the column. Don't add a tab stop for it.
      const width = wrap.firstElementChild.getBoundingClientRect().width;
      const wide = width > wrap.getBoundingClientRect().width && wrap.scrollWidth > wrap.clientWidth;
      if (wrap.classList.contains('wide') === wide) continue;
      wrap.classList.toggle('wide', wide);
      if (wide) wrap.tabIndex = 0;
      else wrap.removeAttribute('tabindex');
    }
  });
  $('main').addEventListener('keydown', event => {
    const span = event.target;
    if (!span.matches('.mathwrap.wide') || event.altKey || event.ctrlKey || event.metaKey ||
        event.shiftKey || event.isComposing) return;
    switch (event.key) {
      case 'ArrowLeft': span.scrollLeft -= 64; break;
      case 'ArrowRight': span.scrollLeft += 64; break;
      case 'Home': span.scrollLeft = 0; break;
      case 'End': span.scrollLeft = span.scrollWidth; break;
      default: return;
    }
    event.preventDefault();
  });
  function formula(raw) {
    const html = formulas.get(raw);
    if (!html) return el('code', raw, 'tex');
    const wrap = el('span', '', raw.startsWith('$$') ? 'mathwrap display' : 'mathwrap');
    wrap.innerHTML = html;
    widths.observe(wrap);
    widths.observe(wrap.firstElementChild);
    return wrap;
  }

  function formatted(text = '') {
    const content = document.createDocumentFragment();
    let end = 0;
    for (const m of text.matchAll(/(\${1,2})([^$]+?)\1|^(\*{1,2})([^\n*$]+)\3(?=\s|$)/gm)) {
      content.append(text.slice(end, m.index), m[1] ? formula(m[0]) : el(m[3] === '*' ? 'em' : 'strong', m[4]));
      end = m.index + m[0].length;
    }
    content.append(text.slice(end));
    return content;
  }

  function paragraph(text, cls = 'prose') {
    const block = el('div', '', cls);
    for (const part of (text || '').split(/\n{2,}/)) {
      const p = el('p');
      p.append(formatted(part.trim()));
      block.append(p);
    }
    return block;
  }

  // Arguments can be long. Build their MathML only on first inspection.
  function disclosure(label, fill) {
    const d = el('details');
    d.append(el('summary', label));
    d.ontoggle = () => {
      if (!d.open) return;
      d.ontoggle = null;
      fill(d);
    };
    return d;
  }

  function reference(container, ref) {
    if (!ref) return;
    const row = el('div', '', 'reference');
    if (ref.role) row.append(el('span', ref.role + ' · ', 'muted'));
    row.append(link(ref.label, ref.url));
    if (ref.use) row.append(paragraph(ref.use, 'muted'));
    container.append(row);
  }

  let noticeTimer;
  function notify(text) {
    clearTimeout(noticeTimer);
    $('notice').textContent = text;
    noticeTimer = setTimeout(() => { $('notice').textContent = ''; }, 1800);
  }

  function badge(id) {
    const code = el('code', id);
    const b = button('', async () => {
      try {
        await navigator.clipboard.writeText(id);
      } catch {
        // Local documents can have clipboard permissions disabled.
        const selection = window.getSelection();
        selection.selectAllChildren(code);
        if (!document.execCommand('copy')) return notify('ID selected · Copy manually');
        selection.removeAllRanges();
      }
      notify('Copied ' + id);
    }, 'id-badge');
    b.title = 'Copy ' + id;
    b.setAttribute('aria-label', b.title);
    b.append(code);
    return b;
  }

  function subject(code) {
    const b = button(code, () => filterBy(code), 'subject');
    b.title = 'MSC ' + code + ' · ' + msc.labels[code];
    b.setAttribute('aria-label', 'Filter by ' + b.title);
    return b;
  }

  function subjectLine(codes) {
    const line = el('div', '', 'muted msc-codes');
    for (const [i, code] of codes.entries()) {
      if (i === 0) line.append('Primary');
      if (i === 1) line.append('· Secondary');
      line.append(subject(code));
    }
    return line;
  }

  function topicName(id) {
    const name = document.createDocumentFragment();
    name.append(el('span', modules[id], 'module-name'));
    if (questions[id]) name.append(el('span', answerLabel(questions[id]), 'answer-label'));
    name.append(badge(id));
    return name;
  }

  // Only the title follows the proof hash. Keep the exact key selectable beside it.
  function resultName(key, id = activeTopic) {
    const name = document.createDocumentFragment();
    const title = nodes[key].title;
    if (key === selected && id === activeTopic) name.append(el('span', title));
    else {
      const a = el('a', title);
      a.href = '#' + target(key, id);
      a.className = 'result-link';
      name.append(a);
    }
    name.append(' ', badge(key));
    return name;
  }

  function resultHeading(key) {
    const heading = el('h3', '', 'row');
    heading.append(resultName(key), badge(context(key, activeTopic)));
    if (nodes[key].stopped) heading.append(el('strong', 'Do not cite', 'stop'));
    return heading;
  }

  function inspect(key, label = 'Inspect') {
    const b = button(label, () => go(target(key, activeTopic)));
    b.title = nodes[key].title + ' · ' + key;
    return b;
  }

  function argument(container, key, primary = false) {
    const n = nodes[key], parent = n.parent && nodes[n.parent];
    if (!primary) {
      const links = el('div', '', 'row');
      fileLinks(links, n);
      container.append(links);
    }
    if (parent) {
      container.append(el('h3', 'Shared setting · ' + n.parent));
      if (!primary && parent.claim) container.append(paragraph(parent.claim));
      if (parent.argument) container.append(paragraph(parent.argument));
      container.append(el('h3', 'Argument'));
    }
    container.append(paragraph(n.argument || 'No argument supplied.'));
    // In the main view each use is already paired with its direct input.
    if (!primary && n.kind !== 'group' && n.needs?.length) {
      container.append(el('h3', 'How the inputs are used'));
      for (const edge of n.needs) {
        const text = paragraph(edge.use);
        text.firstChild.prepend(badge(edge.id), ' ');
        container.append(text);
      }
    }
    if (n.notes) container.append(el('h3', 'Notes'), paragraph(n.notes));
    const refs = [...(n.refs || []), ...(parent?.refs || [])];
    if (primary) {
      $('refs').replaceChildren();
      $('references').hidden = !refs.length;
    } else if (refs.length) container.append(el('h3', 'Public references'));
    for (const ref of refs) reference(primary ? $('refs') : container, ref);
  }

  function drawStatement(key) {
    const n = nodes[key], q = questions[activeTopic];
    $('claim-id').replaceChildren(badge(claimId(key)));
    $('title').replaceChildren(formatted(n.title));
    $('module').replaceChildren(topicName(activeTopic));
    if (!memberships.has(owner(key))) $('module').append(' · Auxiliary lemma');
    $('result-msc').replaceChildren(subjectLine(resultCodes(key)));
    $('intro').replaceChildren(paragraph(n.claim || 'No statement supplied.'));
    fileLinks($('statement-link'), n, true, false);
    $('setting').replaceChildren();
    if (n.parent && has(n.parent)) {
      const parent = nodes[n.parent];
      $('setting').append(disclosure('Setting · ' + parent.title, d => {
        d.append(paragraph(parent.claim), inspect(n.parent, 'Inspect ' + n.parent));
      }));
    }
    $('question').replaceChildren();
    if (q) $('question').append(disclosure('Public question and scope', d => {
      d.append(paragraph(q.text), el('h3', 'Answer and scope'), paragraph(q.scope));
      for (const part of q.parts || []) {
        d.append(el('h3', part.id + ' · ' + answerLabel(part)), paragraph(part.text), paragraph(part.scope));
        const links = el('div', '', 'row');
        for (const id of part.results) links.append(inspect(id, id));
        if (links.childElementCount) d.append(links);
      }
      reference(d, q.source);
    }));
    if (topicsFor(key).length > 1) {
      const links = el('div', '', 'row');
      links.append(el('span', 'Also listed under', 'muted'));
      for (const id of topicsFor(key)) {
        if (id === activeTopic) continue;
        const b = button(id, () => go(target(key, id)));
        b.title = modules[id];
        links.append(b);
      }
      $('question').append(links);
    }
  }

  function drawProof(key) {
    const n = nodes[key], choices = alternatives.get(claimId(key));
    $('key').replaceChildren();
    if (choices.length > 1 || key !== claimId(key)) $('key').append(badge(key));
    fileLinks($('proof-link'), n, false, true);
    $('proof').replaceChildren();
    $('proof-title').textContent = proofName(key) + ' proof';
    if (choices.length > 1) {
      for (const option of choices) {
        const b = button(proofName(option) + (nodes[option].stopped ? ' · Do not cite' : ''), () => go(target(option, activeTopic)));
        b.title = option;
        b.setAttribute('aria-pressed', String(option === key));
        $('proof').append(b);
      }
    }
    $('body-proof').open = true;
    $('context').replaceChildren();
    argument($('context'), key, true);
    $('users').replaceChildren();
    const users = (n.users || []).filter(has);
    if (users.length) $('users').append(disclosure('Used directly by · ' + users.length, d => {
      const list = el('div', '', 'row users');
      for (const user of users) {
        const item = el('div');
        item.append(resultName(user));
        list.append(item);
      }
      d.append(list);
    }));
  }

  // The claim index is for switching only. Every edge names one exact proof key.
  function route(root, known = new Set()) {
    const seen = new Set(), steps = [];
    function walk(key) {
      if (seen.has(key)) return;
      seen.add(key);
      if (known.has(key) || !has(key)) return;
      const n = nodes[key];
      for (const edge of n.needs || []) walk(edge.id);
      if (n.kind !== 'group') steps.push(key);
    }
    walk(root);
    return { seen: [...seen], steps };
  }

  function drawCautions() {
    const checks = [
      ['Inputs pending', n => n?.needs === null],
      ['Missing input', n => !n]
    ];
    $('alerts').replaceChildren();
    const shown = new Set();
    for (const key of fullRoute.seen) {
      const n = nodes[key];
      if (!n) continue;
      const proof = n.parent || key;
      const warning = [n.stopped && 'Do not cite.', n.warning, n.scope].filter(Boolean).join(' ');
      if (!warning || shown.has(proof + warning)) continue;
      shown.add(proof + warning);
      $('alerts').append(paragraph(proof + ' · ' + warning, 'warning'));
    }
    for (const [why, test] of checks) {
      const bad = fullRoute.seen.filter(key => test(nodes[key]));
      if (bad.length) $('alerts').append(el('div', why + ' · ' + bad.join(', '), 'warning'));
    }
  }

  function toggle(key, inputButton) {
    if (!accepted.delete(key)) accepted.add(key);
    drawRoute();
    savePage();
    if (inputButton) {
      inputButton.focus({ preventScroll: true });
    } else {
      jumpTo($('route'));
    }
  }

  function premise(key, direct) {
    const b = button('', () => toggle(key, direct && b), 'premise');
    b.dataset.key = key;
    updatePremise(b);
    return b;
  }

  function updatePremise(b) {
    const known = accepted.has(b.dataset.key);
    b.textContent = known ? 'Restore' : 'Accept premise';
    b.title = known ? 'Restore this proof and its inputs' : 'Skip this proof and any unshared inputs';
    b.setAttribute('aria-label', b.textContent + ' · ' + b.dataset.key);
  }

  function addClaim(container, claim) {
    if (!claim) return;
    if (claim.length > 320) container.append(disclosure('Statement', d => d.append(paragraph(claim))));
    else container.append(paragraph(claim, 'excerpt'));
  }

  function drawInputs(n) {
    const group = n.kind === 'group';
    $('label').textContent = group ? 'Parts' : 'Direct inputs';
    $('immediate').replaceChildren();
    $('hint').textContent = '';
    if (!n.needs?.length) {
      $('immediate').append(el('p', n.needs === null ? 'Inputs pending.' : 'No registered inputs.', 'muted'));
      return;
    }
    $('hint').textContent = group ? 'Independent routes' : 'All required';
    for (const { id, use } of n.needs) {
      const input = nodes[id], box = el('article', '', 'input');
      $('immediate').append(box);
      if (!input) {
        box.append(el('code', id + ' · Unavailable'));
        continue;
      }
      box.append(resultHeading(id));
      if (use) box.append(paragraph(use, 'muted'));
      addClaim(box, input.claim);
      box.append(group ? inspect(id, 'Open part') : premise(id, true));
    }
  }

  function dependencies(n, numbers) {
    const line = el('div', '', 'dependencies');
    if (!n.needs?.length) {
      line.textContent = n.needs === null ? 'Inputs pending' : 'Starting point · No other inputs';
      return line;
    }
    const previous = new Set();
    for (const { id } of n.needs) {
      const input = nodes[id];
      if (input?.kind === 'group' && !accepted.has(id)) {
        for (const part of input.needs || []) previous.add(part.id);
      } else previous.add(id);
    }
    if (previous.size) line.append('Read first ');
    for (const key of previous) {
      const num = numbers.get(key);
      if (num) {
        const jump = button('Step ' + num, () => jumpTo($('step' + num)), 'jump');
        jump.title = nodes[key].title;
        line.append(jump);
      } else line.append(el('span', (accepted.has(key) ? 'Accepted ' : 'Pending ') + key));
    }
    return line;
  }

  function drawRoute() {
    const root = nodes[selected];
    const { steps } = accepted.size ? route(selected, accepted) : fullRoute;
    const numbers = new Map(steps.map((key, i) => [key, i + 1]));
    $('immediate').querySelectorAll('.premise').forEach(updatePremise);
    $('number').textContent = accepted.size ? `${steps.length} of ${fullRoute.steps.length} steps` : count(steps.length, 'step');
    $('known').replaceChildren();
    if (accepted.size) {
      $('known').append(el('span', 'Accepted'));
      for (const key of accepted) {
        const b = button(key + ' ×', () => toggle(key));
        b.title = 'Restore ' + key;
        $('known').append(b);
      }
      $('known').append(button('Restore all', () => { accepted.clear(); drawRoute(); savePage(); jumpTo($('route')); }));
      if ($('alerts').childElementCount) {
        $('known').append(button('Warnings still apply', () => jumpTo($('statement')), 'jump stop'));
      }
    }
    const path = document.createDocumentFragment();
    for (const [key, num] of numbers) {
      const n = nodes[key], step = el('li', '', 'step'), desc = el('div');
      step.id = 'step' + num;
      step.tabIndex = -1;
      desc.append(resultHeading(key));
      addClaim(desc, n.claim);
      desc.append(dependencies(n, numbers), disclosure('Argument', d => argument(d, key)));
      if (key !== selected && !(root.kind === 'group' && root.needs?.some(e => e.id === key))) {
        desc.append(premise(key, false));
      }
      step.append(el('span', String(num).padStart(2, '0'), 'no'), desc);
      path.append(step);
    }
    $('path').replaceChildren(path);
    $('route-count').textContent = steps.length;
  }

  function select(key, id, known) {
    selected = key;
    activeTopic = id;
    accepted.clear();
    for (const k of known) accepted.add(k);
    fullRoute = route(key);
    document.title = nodes[key].title + ' · Miri';
    drawStatement(key);
    drawProof(key);
    drawCautions();
    drawInputs(nodes[key]);
    $('sections').replaceChildren();
    for (const [targetId, text, size] of [
      ['statement', 'Statement'], ['argument', 'Proof'], ['references', 'References', $('refs').childElementCount],
      ['inputs', $('label').textContent, nodes[key].needs?.length], ['route', 'Proof route', 0]
    ]) {
      const section = $(targetId);
      if (section.hidden) continue;
      const b = outlineButton(section, text, size);
      if (targetId === 'route') b.lastChild.id = 'route-count';
      $('sections').append(b);
    }
    drawRoute();
  }

  const topics = Object.keys(results);
  // Use the catalogue's order in each context, including filtered views.
  const topicKeys = new Map(topics.map(id => [id, results[id].flatMap(tag => byResult.get(tag))]));
  for (const key of keys) {
    if (!memberships.has(owner(key))) topicKeys.get(nodes[key].module).push(key);
  }
  const count = (n, noun) => `${n} ${noun}${n === 1 ? '' : 's'}`;
  function totals(ids) {
    const size = new Set(ids.flatMap(id => results[id])).size;
    return count(ids.length, 'topic') + ' · ' + count(size, 'result');
  }

  const narrow = matchMedia('(max-width: 820px)');
  const phone = matchMedia('(max-width: 420px)');
  function searchPrompt() {
    $('search').placeholder = phone.matches ? 'Search all' : 'Search all collections';
  }
  phone.onchange = searchPrompt;
  searchPrompt();
  function closeMenu() {
    $('menu').close();
    $('rail').append($('outline'));
  }
  function jumpTo(item) {
    if ($('menu').open) closeMenu();
    if (item === $('argument')) $('body-proof').open = true;
    item.focus({ preventScroll: true });
    item.scrollIntoView({ block: 'start' });
  }

  let landmarks = [], current;
  function outlineButton(section, text, size) {
    const b = button(text, () => jumpTo(section));
    if (size !== undefined) b.append(el('small', size));
    landmarks.push({ section, b });
    return b;
  }

  function markSection() {
    const edge = document.querySelector('header').offsetHeight + 60;
    let active = landmarks[0];
    for (const item of landmarks) {
      if (item.section.getBoundingClientRect().top > edge) break;
      active = item;
    }
    if (window.scrollY > 0 && window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) {
      active = landmarks.at(-1);
    }
    if (current === active) return;
    current?.b.removeAttribute('aria-current');
    current = active;
    active?.b.setAttribute('aria-current', 'location');
    if (!narrow.matches && active) {
      const rect = active.b.getBoundingClientRect();
      const panel = active.b.parentElement;
      const bounds = panel.getBoundingClientRect();
      if (rect.top < bounds.top || rect.bottom > bounds.bottom) panel.scrollTop += rect.top - bounds.top;
    }
  }

  function drawCatalogue(matches, filtering) {
    const name = filtering ? 'Search results' : categories[collection];
    document.title = name + ' · Miri';
    $('catalogue-title').textContent = name;
    const ids = topics.filter(h => h[0] === collection);
    $('total').textContent = filtering ? matches.size + (matches.size === 1 ? ' match' : ' matches') : totals(ids);
    $('filters').replaceChildren();
    if (filtering) {
      const code = $('msc').value;
      if (code) $('filters').append(button(code + ' · ' + msc.labels[code] + ' ×', () => filterBy('')));
      $('filters').append(button('Clear filters', () => {
        $('search').value = '';
        filterBy('');
      }, 'jump'));
    }
    for (const b of $('categories').children) {
      b.setAttribute('aria-pressed', String(!filtering && b.value === collection));
    }
    const list = document.createDocumentFragment();
    $('topic-links').replaceChildren();
    $('topic-links').scrollTop = 0;
    $('topics-label').hidden = !matches.size;
    if (!matches.size) list.append(el('p', 'No results for these filters.', 'muted'));
    let previousType = '', previousCode = '';
    for (const id of topics) {
      if (!filtering && id[0] !== collection) continue;
      const entries = filtering ? topicKeys.get(id).filter(k => matches.get(k)?.includes(id)) : results[id];
      if (!entries?.length) continue;
      const codes = msc.topics[id];
      if (previousType !== id[0]) {
        if (filtering) list.append(el('h2', categories[id[0]], 'msc-collection'));
        previousType = id[0];
        previousCode = '';
      }
      const classification = el('div', '', 'classification');
      for (const size of [2, 3]) {
        const code = codes[0].slice(0, size);
        if (code === previousCode.slice(0, size)) continue;
        const label = el('h' + (size + Number(filtering)));
        label.append(subject(code), ' ' + msc.labels[code]);
        classification.append(label);
      }
      if (classification.childElementCount) list.append(classification);
      previousCode = codes[0];
      const box = el('section', '', 'topic');
      box.tabIndex = -1;
      $('topic-links').append(outlineButton(box, modules[id]));
      const heading = el(filtering ? 'h5' : 'h4', '', 'row');
      heading.append(topicName(id));
      box.append(heading, subjectLine(codes));
      for (const key of entries) {
        const row = el('div', '', 'entry');
        row.append(resultName(key, id));
        const extra = resultCodes(key).slice(msc.topics[nodes[key].module].length);
        if (extra.length) {
          const line = el('div', 'Additional MSC ', 'muted');
          for (const code of extra) line.append(subject(code));
          row.append(line);
        }
        if (nodes[key].stopped) row.append(el('strong', 'Do not cite', 'stop'));
        box.append(row);
      }
      list.append(box);
    }
    $('topics').replaceChildren(list);
  }

  function choices(requested, proof) {
    const raw = $('search').value.trim();
    const code = raw.toUpperCase().replace(/^MSC\s+/, '');
    const byCode = Object.hasOwn(msc.labels, code) && (code.length > 2 || /^msc\s/i.test(raw));
    const q = byCode ? '' : raw.toLowerCase();
    const filters = [$('msc').value, byCode && code].filter(Boolean);
    const filtering = !!(raw || filters.length);
    // Filter on each question, not on the first question sharing its proof.
    const outcome = ['proved', 'disproved', 'mixed', 'descriptive'].includes(q);
    const matches = new Map(), options = [];
    for (const k of keys) {
      if (!memberships.has(owner(k)) && k !== selected && q !== k.toLowerCase()) continue;
      // Subject browsing counts full results, not parts or alternative proofs.
      if (filters.length && !q && !Object.hasOwn(msc.results, k)) continue;
      const ids = topicsFor(k).filter(id => {
        const codes = browseCodes(k, id);
        if (!filters.every(f => codes.some(c => c.startsWith(f)))) return false;
        if (outcome) return questions[id]?.label?.toLowerCase().split(' · ').includes(q);
        return !q || topicIndex.get(id).includes(q) || index.get(k).includes(q) ||
          codes.some(c => msc.labels[c].toLowerCase().includes(q));
      });
      if (!ids.length) continue;
      matches.set(k, ids);
    }
    for (const [topic, entries] of topicKeys) {
      for (const k of entries) {
        const ids = matches.get(k);
        if (!ids) continue;
        const id = ids.includes(requested) ? requested : ids.includes(nodes[k].module) ? nodes[k].module : ids[0];
        if (id === topic) options.push(new Option(`${nodes[k].title} · ${k} · ${id}`, target(k, id)));
      }
    }
    $('goal').disabled = !matches.size;
    if (!proof) options.unshift(new Option(matches.size ? 'Choose a result or proof' : 'No matches', ''));
    $('goal').replaceChildren(...options);
    $('msc-label').textContent = $('msc').value || 'MSC 2020';
    if (proof) $('goal').value = target(selected, activeTopic);
    else drawCatalogue(matches, filtering);
  }

  function hashKey() {
    try { return decodeURIComponent(location.hash.slice(1)); }
    catch { return ''; }
  }

  // Keep the original public hashes. Filter state and the return position
  // belong to this history entry, not to the identifier of a proof.
  let origin;
  function browseState() {
    return { collection, search: $('search').value, msc: $('msc').value, y: window.scrollY };
  }
  function savePage() {
    history.replaceState(selected ? {
      origin, known: [...accepted], collapsed: !$('body-proof').open
    } : { browse: browseState() }, '');
  }

  function render(address, state = {}) {
    const [key, requested] = address.split('/');
    // An old shared proof hash may now refer to a separate corollary.
    const detached = has(key) && Object.hasOwn(questions, requested) && !topicsFor(key).includes(requested);
    const proof = has(key) && !detached;
    const browse = state.browse;
    origin = state.origin;
    collection = proof ? context(key, requested)[0] : detached ? requested[0] :
      browse?.collection || (Object.hasOwn(categories, key) ? key : home);
    const query = detached ? requested : browse?.search || '';
    if ($('search').value !== query) $('search').value = query;
    $('msc').value = browse?.msc || '';
    landmarks = [];
    $('notice').textContent = '';
    document.body.classList.toggle('reading', proof);
    $('open-search').setAttribute('aria-expanded', 'false');
    $('menu-label').textContent = proof ? 'Sections' : 'Collections';
    $('result').hidden = $('proof-nav').hidden = $('mobile-back').hidden = $('open-search').hidden = !proof;
    $('catalogue').hidden = $('browse-nav').hidden = proof;
    if (proof) {
      select(key, context(key, requested), state.known || []);
      $('body-proof').open = !state.collapsed;
    } else selected = activeTopic = undefined;
    choices(requested, proof);
    savePage();
    requestAnimationFrame(markSection);
  }

  function go(address, browse) {
    if ($('menu').open) closeMenu();
    const from = selected ? origin : { ...browseState(), entry: address };
    if (hashKey() !== address || !!browse || !selected) history.pushState(null, '', '#' + address);
    render(address, { browse, origin: from });
    window.scrollTo(0, browse?.y || 0);
    const entry = browse?.entry && [...$('topics').querySelectorAll('a')].find(a => a.hash === '#' + browse.entry);
    (entry || $(selected ? 'title' : 'catalogue-title')).focus({ preventScroll: true });
  }

  function filterBy(code) {
    const browse = { ...browseState(), msc: code, y: 0 };
    if (selected) history.pushState(null, '', '#' + collection);
    render(collection, { browse });
    window.scrollTo(0, 0);
  }

  $('empty').hidden = true;
  $('categories').title = totals(topics);
  for (const [prefix, name] of Object.entries(categories)) {
    const ids = topics.filter(h => h[0] === prefix);
    const b = button(name, () => go(prefix));
    b.value = prefix;
    b.title = totals(ids);
    b.append(el('small', new Set(ids.flatMap(id => results[id])).size));
    $('categories').append(b);
  }
  $('catalogue-link').onclick = $('mobile-back').onclick = () => go(origin?.collection || collection, origin);
  $('goal').onchange = event => { if (event.target.value) go(event.target.value); };
  $('msc').onchange = $('search').oninput = () => filterBy($('msc').value);
  $('search').onkeydown = event => {
    if (event.isComposing) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      if (!selected && ($('search').value || $('msc').value)) {
        $('search').value = '';
        filterBy('');
      } else {
        $('open-search').setAttribute('aria-expanded', 'false');
        $('search').blur();
      }
    }
    if (event.key !== 'Enter' || selected || $('goal').disabled) return;
    const raw = $('search').value.trim().toLowerCase();
    const entries = [...$('topics').querySelectorAll('.entry a')];
    const exact = entries.find(a => a.hash.slice(1).split('/')[0].toLowerCase() === raw);
    (exact || entries[0])?.click();
  };
  $('main').addEventListener('click', event => {
    const a = event.target.closest('a.result-link');
    if (!a || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    go(a.hash.slice(1));
  });
  document.querySelector('.skip').onclick = event => {
    event.preventDefault();
    jumpTo($('main'));
  };
  $('open-menu').onclick = () => {
    $('menu').append($('outline'));
    $('menu').showModal();
  };
  $('close-menu').onclick = $('menu').oncancel = closeMenu;
  $('menu').onclick = e => { if (e.target === $('menu') && e.clientX < $('menu').getBoundingClientRect().left) closeMenu(); };
  narrow.onchange = closeMenu;
  function openSearch() {
    $('open-search').setAttribute('aria-expanded', 'true');
    $('search').select();
  }
  $('open-search').onclick = () => {
    if ($('open-search').getAttribute('aria-expanded') === 'true') $('open-search').setAttribute('aria-expanded', 'false');
    else openSearch();
  };
  window.addEventListener('keydown', event => {
    if (event.key === '/' && !event.metaKey && !event.ctrlKey && !event.altKey && !event.isComposing &&
        !event.target.matches('input, select') && !$('menu').open) {
      event.preventDefault();
      openSearch();
    }
  });
  $('body-proof').ontoggle = savePage;
  window.addEventListener('scroll', markSection, { passive: true });
  window.addEventListener('resize', markSection);
  window.onpopstate = event => {
    if ($('menu').open) closeMenu();
    render(hashKey(), event.state || {});
  };
  render(hashKey(), history.state || {});
})();
