// 五專作業頁：精選作品 + 依科目瀏覽全部作業

// 共用的導覽列和頁腳（和首頁同一份）
function loadFragment(path, id, done) {
    fetch(path).then(r => r.text()).then(html => {
        const el = document.getElementById(id);
        if (!el) return;
        el.innerHTML = html;
        if (done) done();
    });
}

const SUBJECT_LABEL = {
    c: 'C / C++', java: 'Java', python: 'Python', web: '網頁設計',
    verilog: 'Verilog', database: '資料庫', linux: 'Linux', competition: '競賽'
};

let summary = [];
let featured = [];
let featuredPaths = new Set();   // 精選作品用到的資料夾與檔案，在檔案樹上標星號
let current = null;              // 目前展開的科目（_index.json 內容）
let flatList = [];

/* ---------- 精選作品 ---------- */

const GROUPS = [
    { kind: 'web', title: '網頁作品' },
    { kind: 'code', title: '程式作品' },
    { kind: 'doc', title: '競賽作品' }
];

function baseName(p) { return p.split('/').pop(); }

function frameHtml(f) {
    if (f.kind === 'web') {
        const view = f.thumb
            ? `<img src="${encodePath(f.thumb)}" alt="${escapeHtml(f.title)} 的網頁畫面" loading="lazy">`
            : `<div class="emoji-view" aria-hidden="true">${f.icon || '🌐'}</div>`;
        return `<div class="frame"><div class="frame-bar"><i></i><i></i><i></i><span class="addr">${escapeHtml(baseName(f.demo))}</span></div>
            <div class="frame-view">${view}</div></div>`;
    }
    const file = baseName(f.main);
    let view;
    if (f.thumb) {
        view = `<div class="frame-view ${f.kind === 'doc' ? 'contain' : ''}"><img src="${encodePath(f.thumb)}" alt="${escapeHtml(f.title)}" loading="lazy"></div>`;
    } else {
        const lines = (f.snippet || '').split('\n').map(l => `<span>${escapeHtml(l) || ' '}</span>`).join('');
        view = `<div class="frame-view codeview"><pre class="code" aria-label="${escapeHtml(file)} 程式碼片段">${lines}</pre></div>`;
    }
    return `<div class="frame"><div class="frame-bar"><i></i><i></i><i></i><span class="tab">${escapeHtml(file)}</span></div>${view}</div>`;
}

function workHtml(f, lead) {
    const acts = [];
    if (f.demo) acts.push(`<a class="btn-main sm" href="${encodePath(f.demo)}" target="_blank" rel="noopener">開啟網頁</a>`);
    if (f.main) acts.push(`<a class="${f.demo ? 'text-link' : 'btn-main sm'}" href="${viewerLink(f.main)}">${f.kind === 'doc' ? '看成果報告' : '看程式碼'}</a>`);
    if (f.demo && !f.main) acts.push(`<a class="text-link" href="${viewerLink(f.demo)}">看原始碼</a>`);
    acts.push(`<a class="text-link quiet" href="#${encodeURIComponent(f.folder)}" data-path="${escapeHtml(f.folder)}">看整個資料夾</a>`);
    const info = `<div>
            <div class="meta"><b>${escapeHtml((f.tags && f.tags[0]) || SUBJECT_LABEL[f.subject] || f.subject)}</b>${escapeHtml(f.period || '')}</div>
            <h4 class="${lead ? 'lead-title' : ''}">${escapeHtml(f.title)}</h4>
            <p>${escapeHtml(f.desc)}</p>
            <div class="stack">${escapeHtml((f.tags || []).join('、'))}</div>
            <div class="do">${acts.join('')}</div>
        </div>`;
    return `<article class="work${lead ? ' lead' : ''}">${frameHtml(f)}${info}</article>`;
}

function renderFeatured() {
    const box = document.getElementById('featured-groups');
    box.innerHTML = GROUPS.map(g => {
        const items = featured.filter(f => f.kind === g.kind);
        if (!items.length) return '';
        const [first, ...rest] = items;
        return `<div class="group"><h3 class="group-title">${g.title}（${items.length}）</h3>
            ${workHtml(first, true)}
            ${rest.length ? `<div class="works">${rest.map(f => workHtml(f, false)).join('')}</div>` : ''}
        </div>`;
    }).join('');
    box.querySelectorAll('a[data-path]').forEach(a => a.addEventListener('click', e => {
        e.preventDefault();
        openPath(a.dataset.path, true);
    }));
}

/* ---------- 全部作業：檔案樹 ---------- */

function extBadge(name) {
    const ext = extOf(name);
    return `<span class="ext ${kindOf(ext)}">${escapeHtml(ext || 'file')}</span>`;
}
function countFiles(items) {
    return items.reduce((n, x) => n + (x.c ? countFiles(x.c) : 1), 0);
}
function star(path) {
    return featuredPaths.has(path) ? '<span class="star-tag">精選</span>' : '';
}

// 資料夾展開時才產生內容，避免一次塞幾千個節點
function buildChildren(details) {
    if (details.dataset.built) return;
    details.appendChild(buildList(details._items, details.dataset.path));
    details.dataset.built = 1;
}
function buildList(items, base) {
    const ul = document.createElement('ul');
    for (const it of items) {
        const li = document.createElement('li');
        const path = base + '/' + it.n;
        if (it.c) {
            const d = document.createElement('details');
            d.dataset.path = path;
            d._items = it.c;
            const label = it.l && it.l !== it.n
                ? `${escapeHtml(it.l)}<span class="sub">${escapeHtml(it.n)}</span>`
                : escapeHtml(it.n);
            d.innerHTML = `<summary>📁 ${label}<span class="sub">${countFiles(it.c)} 個檔案</span>${star(path)}</summary>`;
            d.addEventListener('toggle', () => { if (d.open) buildChildren(d); });
            li.appendChild(d);
        } else {
            li.className = 'file';
            li.dataset.path = path;
            li.innerHTML = `${extBadge(it.n)}<a href="${viewerLink(path)}">${escapeHtml(it.n)}</a>${star(path)}`;
        }
        ul.appendChild(li);
    }
    return ul;
}
function flatten(items, base, out) {
    for (const it of items) {
        const p = base + '/' + it.n;
        if (it.c) flatten(it.c, p, out); else out.push(p);
    }
    return out;
}
function renderTree() {
    const box = document.getElementById('tree');
    box.innerHTML = '';
    const ul = buildList(current.tree, 'hw/' + current.id);
    ul.className = 'tree';
    box.appendChild(ul);
    if (flatList.length <= 20) ul.querySelectorAll(':scope > li > details').forEach(d => { d.open = true; buildChildren(d); });
}
function renderSearch(q) {
    const box = document.getElementById('tree');
    const base = 'hw/' + current.id + '/';
    const hits = flatList.filter(p => p.slice(base.length).toLowerCase().includes(q.toLowerCase()));
    if (!hits.length) { box.innerHTML = '<p class="hint">找不到符合的檔案</p>'; return; }
    const shown = hits.slice(0, 300);
    box.innerHTML = `<p class="hint">找到 ${hits.length} 個檔案${hits.length > 300 ? '（只顯示前 300 個）' : ''}</p>` +
        '<ul class="tree">' + shown.map(p => {
            const rel = p.slice(base.length);
            return `<li class="file">${extBadge(rel)}<a href="${viewerLink(p)}">${escapeHtml(rel)}</a>${star(p)}</li>`;
        }).join('') + '</ul>';
}

async function openSubject(id) {
    document.querySelectorAll('#tabs button').forEach(b => {
        const on = b.dataset.id === id;
        b.classList.toggle('active', on);
        b.setAttribute('aria-selected', on);
    });
    if (current && current.id === id) return;
    const s = summary.find(x => x.id === id);
    document.getElementById('tree').innerHTML = '<p class="empty">載入中…</p>';
    const res = await fetch('hw/' + encodeURIComponent(id) + '/_index.json');
    current = await res.json();
    flatList = flatten(current.tree, 'hw/' + current.id, []);
    document.getElementById('panel-title').textContent = current.name;
    document.getElementById('panel-desc').textContent = s ? s.desc : '';
    const search = document.getElementById('search');
    search.hidden = false;
    search.value = '';
    renderTree();
}

// 打開某個路徑：展開科目 → 一層層展開資料夾 → 捲動並標亮
async function openPath(path, scroll) {
    const parts = path.split('/');           // hw / 科目 / ...
    await openSubject(parts[1]);
    document.getElementById('search').value = '';
    if (document.querySelector('#tree .tree') === null) renderTree();
    let target = document.getElementById('panel');
    document.getElementById('search').value = '';
    for (let i = 3; i <= parts.length; i++) {
        const p = parts.slice(0, i).join('/');
        const el = [...document.querySelectorAll('#tree details, #tree li.file')].find(x => x.dataset.path === p);
        if (!el) break;
        if (el.tagName === 'DETAILS') { el.open = true; buildChildren(el); }
        target = el;
    }
    document.querySelectorAll('#tree .flash').forEach(x => x.classList.remove('flash'));
    if (target.tagName === 'DETAILS') target.querySelector('summary').classList.add('flash');
    history.replaceState(null, '', '#' + encodeURIComponent(path));
    if (scroll) target.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

/* ---------- 初始化 ---------- */

document.addEventListener('DOMContentLoaded', async () => {
    loadFragment('./loadingPort/nav.html', 'nav-placeholder', () => {
        const a = document.querySelector('.nav-links a[href="homework.html"]');
        if (a) a.classList.add('active');
    });
    loadFragment('./loadingPort/footer.html', 'footer-placeholder');

    document.getElementById('search').addEventListener('input', e => {
        const q = e.target.value.trim();
        q ? renderSearch(q) : renderTree();
    });

    [summary, featured] = await Promise.all([
        fetch('hw/summary.json').then(r => r.json()),
        fetch('hw/featured.json').then(r => r.json())
    ]);
    featured.forEach(f => ['folder', 'main', 'demo'].forEach(k => f[k] && featuredPaths.add(f[k])));

    const total = summary.reduce((n, s) => n + s.files, 0);
    document.getElementById('feat-count').textContent = featured.length;
    document.getElementById('file-count').textContent = total.toLocaleString();

    renderFeatured();

    // 目錄與分頁
    const toc = document.getElementById('toc');
    const tabs = document.getElementById('tabs');
    for (const s of summary) {
        const nFeat = featured.filter(f => f.subject === s.id).length;
        const li = document.createElement('li');
        li.innerHTML = `<a href="#${s.id}">${escapeHtml(s.name)}${nFeat ? `<span class="star" title="${nFeat} 件精選">★${nFeat}</span>` : ''}<span class="n">${s.files}</span></a>`;
        li.querySelector('a').addEventListener('click', async e => {
            e.preventDefault();
            await openSubject(s.id);
            history.replaceState(null, '', '#' + s.id);
            document.getElementById('all').scrollIntoView({ behavior: 'smooth' });
        });
        toc.appendChild(li);

        const b = document.createElement('button');
        b.type = 'button';
        b.dataset.id = s.id;
        b.setAttribute('role', 'tab');
        b.innerHTML = `${escapeHtml(SUBJECT_LABEL[s.id] || s.name)}<span class="n">${s.files}</span>`;
        b.addEventListener('click', () => { openSubject(s.id); history.replaceState(null, '', '#' + s.id); });
        tabs.appendChild(b);
    }

    // 網址 #python 或 #hw/... 直接打開
    const hash = decodeURIComponent(location.hash.slice(1));
    if (summary.some(s => s.id === hash)) {
        await openSubject(hash);
        document.getElementById('all').scrollIntoView();
    } else if (hash.startsWith('hw/')) {
        openPath(hash, true);
    } else {
        openSubject(summary[0].id);   // 預設先打開第一科，分頁下面不會是空的
    }
});
