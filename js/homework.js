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
    c: 'C / C++ / C#', java: 'Java', python: 'Python', web: '網頁設計',
    verilog: 'Verilog', database: '資料庫', linux: 'Linux', competition: '競賽'
};

let summary = [];
let featured = [];
let featuredPaths = new Set();   // 精選作品用到的資料夾與檔案，在檔案樹上標星號
let current = null;              // 目前展開的科目（_index.json 內容）
let flatList = [];

/* ---------- 精選作品 ---------- */

function featCard(f) {
    const card = document.createElement('article');
    card.className = 'feat-card';
    card.dataset.kind = f.kind;

    let media;
    if (f.thumb) {
        media = `<img src="${encodePath(f.thumb)}" alt="${escapeHtml(f.title)} 畫面" loading="lazy">`;
    } else if (f.snippet) {
        media = `<pre class="snippet"><code>${escapeHtml(f.snippet)}</code></pre>`;
    } else {
        media = `<div class="feat-icon">${f.icon || '💻'}</div>`;
    }
    const lang = f.tags && f.tags[0] ? `<span class="media-badge">${escapeHtml(f.tags[0])}</span>` : '';

    const btns = [];
    if (f.demo) btns.push(`<a class="btn sm" href="${encodePath(f.demo)}" target="_blank" rel="noopener">開啟網頁</a>`);
    if (f.main) btns.push(`<a class="btn sm${f.demo ? ' ghost' : ''}" href="${viewerLink(f.main)}">${f.kind === 'doc' ? '看成果報告' : '看程式碼'}</a>`);
    if (f.demo && !f.main) btns.push(`<a class="btn sm ghost" href="${viewerLink(f.demo)}">看原始碼</a>`);
    btns.push(`<a class="link-more" href="#${encodeURIComponent(f.folder)}" data-path="${escapeHtml(f.folder)}">整個資料夾 →</a>`);

    card.innerHTML = `
        <div class="feat-media ${f.thumb ? '' : 'no-thumb'}">${media}${lang}</div>
        <div class="feat-body">
            <div class="feat-meta">
                <span class="subject-tag">${escapeHtml(SUBJECT_LABEL[f.subject] || f.subject)}</span>
                ${f.period ? `<span class="period">${escapeHtml(f.period)}</span>` : ''}
            </div>
            <h3>${escapeHtml(f.title)}</h3>
            <p>${escapeHtml(f.desc)}</p>
            <div class="tags">${(f.tags || []).map(t => `<span>${escapeHtml(t)}</span>`).join('')}</div>
            <div class="feat-actions">${btns.join('')}</div>
        </div>`;
    card.querySelector('.link-more').addEventListener('click', e => {
        e.preventDefault();
        openPath(f.folder, true);
    });
    return card;
}

function renderFeatured() {
    const grid = document.getElementById('feat-grid');
    grid.innerHTML = '';
    featured.forEach(f => grid.appendChild(featCard(f)));
    document.querySelectorAll('#feat-filter .chip').forEach(chip => {
        chip.addEventListener('click', () => {
            document.querySelectorAll('#feat-filter .chip').forEach(c => c.classList.toggle('active', c === chip));
            const k = chip.dataset.kind;
            grid.querySelectorAll('.feat-card').forEach(c => {
                c.hidden = !(k === 'all' || c.dataset.kind === k);
            });
        });
    });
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
    return featuredPaths.has(path) ? '<span class="star-tag">⭐ 精選</span>' : '';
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
    document.querySelectorAll('.subject-card').forEach(c => c.classList.toggle('active', c.dataset.id === id));
    const panel = document.getElementById('panel');
    panel.hidden = false;
    if (current && current.id === id) return;
    document.getElementById('tree').innerHTML = '<p class="hint">載入中…</p>';
    const res = await fetch('hw/' + encodeURIComponent(id) + '/_index.json');
    current = await res.json();
    flatList = flatten(current.tree, 'hw/' + current.id, []);
    document.getElementById('panel-title').textContent = current.name;
    document.getElementById('search').value = '';
    renderTree();
}

// 打開某個路徑：展開科目 → 一層層展開資料夾 → 捲動並標亮
async function openPath(path, scroll) {
    const parts = path.split('/');           // hw / 科目 / ...
    await openSubject(parts[1]);
    document.getElementById('search').value = '';
    if (document.querySelector('#tree .tree') === null) renderTree();
    let target = document.getElementById('panel');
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
    document.getElementById('stats').innerHTML =
        `<div class="stat"><b>${featured.length}</b><span>件精選作品</span></div>` +
        `<div class="stat"><b>${summary.length}</b><span>個科目</span></div>` +
        `<div class="stat"><b>${total.toLocaleString()}</b><span>個檔案</span></div>`;

    renderFeatured();

    const grid = document.getElementById('subjects');
    grid.innerHTML = '';
    for (const s of summary) {
        const nFeat = featured.filter(f => f.subject === s.id).length;
        const b = document.createElement('button');
        b.className = 'subject-card';
        b.dataset.id = s.id;
        b.innerHTML = `<h3>${escapeHtml(s.name)}</h3><p>${escapeHtml(s.desc)}</p>
            <div class="counts"><span class="count">${s.files} 個檔案</span>${nFeat ? `<span class="count star">⭐ ${nFeat} 件精選</span>` : ''}</div>`;
        b.addEventListener('click', async () => {
            await openSubject(s.id);
            history.replaceState(null, '', '#' + s.id);
            document.getElementById('panel').scrollIntoView({ behavior: 'smooth' });
        });
        grid.appendChild(b);
    }

    // 網址 #python 或 #hw/... 直接打開
    const hash = decodeURIComponent(location.hash.slice(1));
    if (summary.some(s => s.id === hash)) {
        await openSubject(hash);
        document.getElementById('panel').scrollIntoView();
    } else if (hash.startsWith('hw/')) {
        openPath(hash, true);
    }
});
