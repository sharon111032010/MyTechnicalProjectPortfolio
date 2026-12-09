// 作業頁與檢視頁共用的小工具
const EXT_KIND = {
    code: ['c','cpp','h','hpp','cs','java','kt','py','v','sv','vhd','ts','js','json','xml','sql','sh','php','jsp','scss','css','txt','md','csv','ipynb'],
    web: ['html','htm'],
    img: ['png','jpg','jpeg','gif','svg','webp','ico'],
    doc: ['pdf','docx','pptx','xlsx']
};
function extOf(name) {
    const i = name.lastIndexOf('.');
    return i > 0 ? name.slice(i + 1).toLowerCase() : '';
}
function kindOf(ext) {
    for (const k in EXT_KIND) if (EXT_KIND[k].includes(ext)) return k;
    return 'code';
}
// 路徑每一段分開編碼（中文、空白、&、@ 都安全）
function encodePath(p) {
    return p.split('/').map(encodeURIComponent).join('/');
}
function viewerLink(path) {
    return 'viewer.html?f=' + encodeURIComponent(path);
}
function escapeHtml(s) {
    return s.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}
function formatSize(b) {
    if (b < 1024) return b + ' B';
    if (b < 1024 * 1024) return (b / 1024).toFixed(1) + ' KB';
    return (b / 1024 / 1024).toFixed(1) + ' MB';
}
