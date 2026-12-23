const $ = (selector, parent = document) => parent.querySelector(selector);
const $$ = (selector, parent = document) => [...parent.querySelectorAll(selector)];

function element(name, properties = {}, ...children) {
  const node = Object.assign(document.createElement(name), properties);
  node.append(...children);
  return node;
}

/* Theme */

$('[data-theme-toggle]').addEventListener('click', () => {
  const root = document.documentElement;
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  root.dataset.theme = dark ? 'light' : 'dark';
  try { localStorage.setItem('theme', root.dataset.theme); } catch {}
});

/* Copy buttons */

let toastTimer;
function toast(message) {
  $('#toast').textContent = message;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { $('#toast').textContent = ''; }, 2500);
}

for (const button of $$('[data-copy]')) {
  const field = button.nextElementSibling;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(field.value);
    } catch {
      field.hidden = false;
      field.select();
      let copied = false;
      try { copied = document.execCommand('copy'); } catch {}
      if (!copied) return toast('Copy the selected text');
      field.hidden = true;
      button.focus();
    }
    toast('Copied');
  });
}

/* Search */

// Drop accents. Every character keeps its place, so a match can be found in the original text.
const normalize = text => text.normalize('NFC').replace(/[^\0-\x7f]/g, c => c.normalize('NFD')[0]).toLowerCase();
const withoutMarks = text => text.replace(/\[\^\d+\]/g, mark => ' '.repeat(mark.length));
const termsOf = query => normalize(query).trim().split(/\s+/).filter(Boolean);

// The panel that shows each section, where that is not the section's own name.
const PANELS = {constraints: 'rules', caveats: 'sources'};

const load = src => new Promise((resolve, reject) => {
  document.head.append(element('script', {src, onload: resolve, onerror: reject}));
});

let library;
function loadLibrary() {
  return library ??= load('./guides.js').then(() => window.LIBRARY.guides.map(guide => {
    const about = normalize([guide.brand, guide.industry, guide.type, ...guide.traits].join(' '));
    return {...guide, about, name: normalize(guide.brand), passages: [], everything: about};
  }));
}

// The text of every guide is large, so it loads after the page is ready to use.
let text;
function loadText() {
  return text ??= loadLibrary().then(async guides => {
    await load('./text.js');
    for (const guide of guides) {
      guide.passages = passagesOf(guide, window.LIBRARY.text[guide.slug]);
      guide.everything = guide.about + ' ' + guide.passages.map(passage => passage.plain).join(' ');
    }
    delete window.LIBRARY.text;
  });
}

function passagesOf(guide, body) {
  const {headings, labels} = window.LIBRARY;
  const passages = [];
  body.split(/^## /m).forEach((chapter, i) => {
    const lines = chapter.split('\n').filter(Boolean);
    const heading = lines.shift().split(' · ')[0];
    if (heading === 'Sources') return;
    const key = headings[heading];
    const section = {
      anchor: i ? PANELS[key] ?? key ?? 'examples' : 'overview',
      label: i ? labels[key] ?? (heading === 'Illustrative excerpts' ? 'Quote' : 'Example') : 'Summary',
    };
    lines.forEach((line, n) => {
      if (line.startsWith('Source: ')) return;
      let text = line.trim().replace(/^(?:>|[-•]|\d{1,2}[.)])\s+/, '').replace(/^What to notice: /, '')
        .replace(/\*+([^\s*][^*]*)\*+/g, '$1');
      if (section.label === 'Quote' && line.startsWith('> ')) {
        text = `“${text}”[^${guide.urls.indexOf(lines[n + 1].slice(8)) + 1}]`;
      }
      passages.push({...section, text, plain: normalize(withoutMarks(text))});
    });
  });
  return passages;
}

const matches = (guide, terms) => terms.every(term => guide.everything.includes(term));

function findPassage(guide, terms) {
  if (terms.every(term => guide.about.includes(term))) return null;
  const phrase = terms.join(' ');
  return guide.passages.find(passage => passage.plain.includes(phrase))
    ?? guide.passages.find(passage => terms.every(term => passage.plain.includes(term)))
    ?? guide.passages.find(passage => terms.some(term => !guide.about.includes(term) && passage.plain.includes(term)));
}

function highlight(text, terms) {
  const plain = normalize(text);
  const parts = [];
  let end = 0;
  while (end < text.length) {
    const next = terms.map(term => [plain.indexOf(term, end), term.length]).filter(([at]) => at >= 0)
      .sort((a, b) => a[0] - b[0] || b[1] - a[1])[0];
    if (!next) break;
    parts.push(text.slice(end, next[0]), element('mark', {}, text.slice(next[0], next[0] + next[1])));
    end = next[0] + next[1];
  }
  return [...parts, text.slice(end)];
}

function snippet(guide, passage, terms) {
  const {text, plain} = passage;
  const phrase = plain.indexOf(terms.join(' '));
  const found = phrase >= 0 ? phrase : Math.min(...terms.map(term => plain.indexOf(term)).filter(at => at >= 0));
  let start = found < 60 ? 0 : text.indexOf(' ', found - 50) + 1;
  if (start > found) start = found;
  let end = found + 130 >= text.length ? text.length : text.lastIndexOf(' ', found + 130);
  if (end <= found) end = text.length;
  // Never cut a quotation off from its citation.
  for (const quote of text.matchAll(/["“][^"“”]+["”]\[\^\d+\]/g)) {
    const close = quote.index + quote[0].length;
    if (quote.index < start && start < close) start = quote.index;
    if (quote.index < end && end < close) end = close;
  }
  const parts = text.slice(start, end).split(/\[\^(\d+)\]/).flatMap((part, i) => {
    if (i % 2 === 0) return highlight(part, terms);
    const label = `Source ${part}: ${guide.urls[part - 1]}, read ${guide.read}`;
    return element('sup', {}, element('a', {href: guide.urls[part - 1], title: label, ariaLabel: label}, part));
  });
  return [element('a', {className: 'where', href: `${guide.href}#${passage.anchor}`}, passage.label), ' ',
          start ? '…' : '', ...parts, end < text.length ? '…' : ''];
}

const isTyping = target => target.closest('input:not([type=radio], [type=checkbox]), textarea, select');
function onShortcut(open) {
  addEventListener('keydown', event => {
    const slash = event.key === '/' && !event.metaKey && !event.ctrlKey && !isTyping(event.target);
    if (!slash && !(event.key === 'k' && (event.metaKey || event.ctrlKey))) return;
    event.preventDefault();
    open();
  });
}

/* Library */

const form = $('#library');
if (form) {
  const PER_PAGE = 24;   // library.css hides the cards after this many until the script is ready
  const cards = $('.cards');
  const results = $('.results');
  const pager = $('.pager');
  let page = 1;
  const items = new Map($$('.card').map(card => [card.dataset.slug, card]));
  const facets = $$('.filters input');
  const query = form.elements.q;
  const sort = form.elements.sort;
  const chosen = name => facets.filter(input => input.name === name && input.checked && input.value).map(input => input.value);

  const orders = {
    name: () => 0,
    plain: (a, b) => (a.levels.promotional ?? 9) - (b.levels.promotional ?? 9),
    sources: (a, b) => b.urls.length - a.urls.length,
  };
  const order = key => orders[key] ?? ((a, b) => (b.levels[key] ?? 0) - (a.levels[key] ?? 0));

  function setView(view) {
    cards.classList.toggle('list', view === 'list');
    for (const input of $$('#view input')) input.checked = input.value === view;
  }

  function readAddress() {
    const address = new URLSearchParams(location.search);
    query.value = address.get('q') ?? '';
    sort.value = address.get('sort') ?? 'name';
    if (!sort.value) sort.value = 'name';
    page = Math.max(1, Number.parseInt(address.get('page')) || 1);
    for (const input of facets) {
      input.checked = input.value ? address.getAll(input.name).includes(input.value) : !address.has(input.name);
    }
  }

  function addressOf(page) {
    const address = new URLSearchParams();
    if (query.value.trim()) address.set('q', query.value.trim());
    for (const name of ['type', 'industry', 'trait']) chosen(name).forEach(value => address.append(name, value));
    if (sort.value !== 'name') address.set('sort', sort.value);
    if (page > 1) address.set('page', page);
    return address.size ? `?${address}` : location.pathname;
  }

  // A page opened from disk may not be allowed to change its address.
  function writeAddress(method = 'replaceState') {
    try { history[method](null, '', addressOf(page)); } catch {}
  }

  function showPager(at, pages, guides) {
    const link = (to, text, properties = {}) => element('a', {
      ...(to >= 1 && to <= pages ? {href: addressOf(to)} : {role: 'link', ariaDisabled: true}), ...properties,
      onclick: event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || !event.currentTarget.href) return;
        event.preventDefault();
        if (to === at) return;
        page = to;
        writeAddress('pushState');
        update(guides);
        results.focus({preventScroll: true});
        results.scrollIntoView({behavior: 'instant'});
      },
    }, text);
    // The first page, the last, and those beside this one. A gap of one page shows that page.
    const near = Array.from({length: pages}, (_, i) => i + 1).filter(n =>
      n === 1 || n === pages || Math.abs(n - at) < 2 || (n === 2 && at === 4) || (n === pages - 1 && at === pages - 3));
    const numbers = near.flatMap((n, i) => [
      ...(i && n - near[i - 1] > 1 ? [element('span', {}, '…')] : []),
      link(n, n, {ariaLabel: `Page ${n}`, ariaCurrent: n === at ? 'page' : null}),
    ]);
    pager.hidden = pages < 2;
    pager.replaceChildren(link(at - 1, 'Previous'), element('div', {className: 'numbers'}, ...numbers),
                          element('span', {className: 'position'}, `${at} of ${pages}`), link(at + 1, 'Next'));
  }

  function update(guides) {
    const terms = termsOf(query.value);
    const type = chosen('type');
    const industry = chosen('industry');
    const trait = chosen('trait');
    const found = guides.filter(guide => matches(guide, terms));
    const tests = {
      type: guide => !type.length || type.includes(guide.type),
      industry: guide => !industry.length || industry.includes(guide.industry),
      trait: guide => trait.every(value => guide.traits.includes(value)),
    };
    const passing = skipped => found.filter(guide =>
      Object.entries(tests).every(([name, test]) => name === skipped || test(guide)));

    const shown = passing();
    // While searching, guides whose own name matches come first, unless another order was chosen.
    const named = guide => terms.length && sort.value === 'name' && terms.every(term => guide.name.includes(term));
    shown.sort((a, b) => named(b) - named(a) || order(sort.value)(a, b) || a.name.localeCompare(b.name));
    for (const card of items.values()) card.hidden = true;
    const pages = Math.max(1, Math.ceil(shown.length / PER_PAGE));
    // Results can grow when the full text arrives, so the page asked for is kept.
    const at = Math.min(page, pages);
    for (const guide of shown.slice((at - 1) * PER_PAGE, at * PER_PAGE)) {
      const card = items.get(guide.slug);
      const passage = terms.length ? findPassage(guide, terms) : null;
      const match = $('.match', card);
      match.hidden = !passage;
      match.replaceChildren(...(passage ? snippet(guide, passage, terms) : []));
      card.classList.toggle('matched', Boolean(passage));
      card.hidden = false;
      cards.append(card);
    }
    cards.classList.add('ready');
    showPager(at, pages, guides);

    // Count what each choice would leave, so a dead end is visible before it is chosen.
    for (const input of facets) {
      const pool = passing(input.name === 'trait' ? null : input.name);
      const count = pool.filter(guide => !input.value || guide[input.name] === input.value
        || guide.traits.includes(input.value)).length;
      input.nextElementSibling.nextElementSibling.textContent = count;
      input.closest('label').classList.toggle('none', !count && !input.checked);
    }

    const active = facets.filter(input => input.checked && input.value);
    $('#count').textContent = (shown.length === guides.length ? `${guides.length} guides`
      : `${shown.length} of ${guides.length} guides`) + (pages > 1 ? `, page ${at} of ${pages}` : '');
    $('#active').replaceChildren(...active.map(input => element('button', {
      type: 'button', ariaLabel: `Remove filter: ${input.value}`,
      onclick: () => {
        const off = input.type === 'radio' ? facets.find(other => other.name === input.name && !other.value) : input;
        off.checked = input.type === 'radio';
        change();
        ($('#active button') ?? query).focus();
      },
    }, input.value)), ...(active.length || terms.length
      ? [element('button', {type: 'button', className: 'clear', onclick: clearAll}, 'Clear all')] : []));
    $('#show-filters span').textContent = active.length ? `Filters (${active.length})` : 'Filters';
    $('.empty').hidden = shown.length > 0;
  }

  let change = () => {};
  function clearAll() {
    query.value = '';
    for (const input of facets) input.checked = !input.value;
    change();
    query.focus();
  }

  let view = '';
  try { view = localStorage.getItem('view') ?? ''; } catch {}
  setView(view);
  $('#view').addEventListener('change', event => {
    event.stopPropagation();
    setView(event.target.value);
    try { localStorage.setItem('view', event.target.value); } catch {}
  });
  $('#show-filters').addEventListener('click', event => {
    const open = $('#filters').classList.toggle('open');
    event.currentTarget.ariaExpanded = open;
  });
  form.addEventListener('submit', event => event.preventDefault());
  $('[data-clear]').addEventListener('click', clearAll);
  onShortcut(() => query.select());

  // The chosen card grows into the guide's heading.
  cards.addEventListener('click', event => {
    const card = event.target.closest('h2 a')?.closest('.card');
    for (const other of items.values()) other.style.viewTransitionName = other === card ? `guide-${card.dataset.slug}` : '';
  });

  readAddress();
  loadLibrary().then(guides => {
    change = () => { page = 1; writeAddress(); update(guides); };
    query.addEventListener('input', () => change());
    addEventListener('popstate', () => { readAddress(); update(guides); });
    form.addEventListener('change', event => { if (event.target !== query) change(); });
    update(guides);
    const addText = () => loadText().then(() => { if (query.value.trim()) update(guides); },
      () => { $('#count').textContent = 'Only names and traits can be searched. Reload the page to search the full text.'; });
    if (query.value.trim()) addText();
    query.addEventListener('focus', addText, {once: true});
    addEventListener('load', () => setTimeout(addText, 1500), {once: true});
  }, () => {
    cards.classList.add('ready');
    $('#count').textContent = 'Search and filters could not load. Reload the page to try again.';
  });
}

/* Guide finder */

const finder = $('#finder');
if (finder) {
  const query = $('input', finder);
  const list = $('ul', finder);

  function show(guides) {
    const terms = termsOf(query.value);
    const found = guides.filter(guide => matches(guide, terms));
    const named = guide => terms.length && terms.every(term => guide.name.includes(term));
    found.sort((a, b) => named(b) - named(a));
    $('[role=status]', finder).textContent = `${found.length} of ${guides.length} guides`;
    list.replaceChildren(...found.map(guide => {
      const passage = terms.length ? findPassage(guide, terms) : null;
      return element('li', {},
        element('a', {className: 'guide', href: guide.href}, element('strong', {}, guide.brand),
                element('span', {}, guide.traits.join(', '))),
        ...(passage ? [element('p', {className: 'match'}, ...snippet(guide, passage, terms))] : []));
    }));
    if (!found.length) list.append(element('li', {className: 'none'}, 'No guides match. Try a shorter search.'));
  }

  async function open() {
    if (finder.open) return query.select();
    finder.showModal();
    query.select();
    try {
      const guides = await loadLibrary();
      query.oninput = () => show(guides);
      show(guides);
      await loadText();
      show(guides);
    } catch {
      list.replaceChildren(element('li', {className: 'none'}, 'Search could not load. Reload the page to try again.'));
    }
  }

  $('[data-find]').addEventListener('click', open);
  $('[data-close]').addEventListener('click', () => finder.close());
  finder.addEventListener('click', event => { if (event.target === finder) finder.close(); });
  finder.addEventListener('keydown', event => {
    const links = $$('a.guide', list);
    if (event.key === 'Enter' && event.target === query && links.length) links[0].click();
    if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
    event.preventDefault();
    const next = links.indexOf(document.activeElement) + (event.key === 'ArrowDown' ? 1 : -1);
    (links[Math.min(next, links.length - 1)] ?? query).focus();
  });
  onShortcut(open);
}

/* Profile tabs. Without this script every panel is shown and the tabs are ordinary links. */

const groups = $$('[data-tabs]').map(bar => {
  const tabs = $$('a', bar);
  const panels = tabs.map(tab => document.getElementById(tab.hash.slice(1)));
  bar.role = 'tablist';
  tabs.forEach((tab, i) => {
    tab.role = 'tab';
    tab.id = 'tab-' + panels[i].id;
    tab.setAttribute('aria-controls', panels[i].id);
    panels[i].role = 'tabpanel';
    panels[i].tabIndex = -1;
    panels[i].setAttribute('aria-labelledby', tab.id);
  });
  bar.addEventListener('keydown', event => {
    const at = tabs.indexOf(event.target);
    const next = {ArrowRight: at + 1, ArrowDown: at + 1, ArrowLeft: at - 1, ArrowUp: at - 1,
                  Home: 0, End: tabs.length - 1}[event.key];
    if (next === undefined) return;
    event.preventDefault();
    const tab = tabs[(next + tabs.length) % tabs.length];
    tab.focus();
    tab.click();
  });
  const select = chosen => tabs.forEach((tab, i) => {
    const on = i === chosen;
    tab.ariaSelected = on;
    tab.tabIndex = on ? 0 : -1;
    panels[i].hidden = !on;
    if (on && bar.scrollWidth > bar.clientWidth) {
      bar.scrollLeft = tab.offsetLeft - (bar.clientWidth - tab.offsetWidth) / 2;
    }
  });
  select(0);
  return {bar, panels, select};
});

function openPanel(id) {
  const target = document.getElementById(id);
  let opened = false;
  for (const {panels, select} of groups) {
    const at = panels.findIndex(panel => panel.contains(target));
    if (target && at >= 0) {
      select(at);
      opened = true;
    }
  }
  return opened;
}

if (groups.length) {
  const [main] = groups;
  const goTo = (id, moved) => {
    if (!openPanel(id)) return;
    // Bring the start of the new panel into view, unless it already is.
    const panel = main.panels.find(item => !item.hidden);
    const top = panel.getBoundingClientRect().top - main.bar.offsetHeight - 32;
    if (moved || top < 0) scrollBy({top, behavior: 'instant'});
  };
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey) return;
    const id = link.hash.slice(1);
    if (!groups.some(({panels}) => panels.some(panel => panel.id === id))) return;
    event.preventDefault();
    if (location.hash !== link.hash) history.pushState(null, '', link.hash);
    goTo(id, link.role !== 'tab');
    if (link.role !== 'tab') document.getElementById(id).focus({preventScroll: true});
  });
  addEventListener('popstate', () => openPanel(location.hash.slice(1) || main.panels[0].id));
  if (location.hash) goTo(location.hash.slice(1), true);

  // Go back to the library the way the reader left it.
  const back = $('.back');
  if (document.referrer.split('?')[0].replace(/index\.html$/, '') === new URL('./', location).href) back.href = document.referrer;
}
