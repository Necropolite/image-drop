'use strict';
const $ = id => document.getElementById(id);
const picker = $('files'), drop = $('drop'), list = $('list');
let generation = 0, pending = 0, total = 0;
const urls = new Set();
const formatSize = n => n < 1024 * 1024 ? `${Math.max(1, Math.round(n / 1024))} KB` : `${(n / 1024 / 1024).toFixed(1)} MB`;
function update() {
  $('results').hidden = !total;
  $('count').textContent = `${total} ${total === 1 ? 'image' : 'images'}`;
  $('status').textContent = pending ? `Preparing ${pending} ${pending === 1 ? 'image' : 'images'}…` : 'Your files stay in this browser. Nothing is uploaded.';
}
function message(row, file, text) {
  const detail = document.createElement('div'); detail.className = 'detail';
  const name = document.createElement('div'); name.className = 'name'; name.textContent = file.name;
  const meta = document.createElement('div'); meta.className = 'meta'; meta.textContent = text;
  detail.append(name, meta); row.replaceChildren(detail); return meta;
}
async function convert(file, batch) {
  if (batch !== generation) return;
  total++; pending++; const row = document.createElement('div'); row.className = 'result'; list.append(row);
  message(row, file, 'Preparing JPEG…'); update();
  let sourceURL;
  try {
    if (!/\.(jpe?g|png|webp|bmp)$/i.test(file.name)) throw new Error('This preview supports JPG, PNG, WebP and BMP images.');
    if (file.size > 40 * 1024 * 1024) throw new Error('This preview accepts images up to 40 MB.');
    sourceURL = URL.createObjectURL(file);
    const img = new Image(); img.src = sourceURL; await img.decode();
    if (batch !== generation) return;
    const w = img.naturalWidth, h = img.naturalHeight;
    if (!w || !h || w * h > 32000000 || w > 16384 || h > 16384) throw new Error('This image is too large for the browser preview.');
    const canvas = document.createElement('canvas'); canvas.width = w; canvas.height = h;
    const ctx = canvas.getContext('2d'); if (!ctx) throw new Error('Image conversion is unavailable in this browser.');
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h); ctx.drawImage(img, 0, 0);
    const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/jpeg', 0.92));
    canvas.width = canvas.height = 0;
    if (batch !== generation) return;
    if (!blob) throw new Error('The browser could not convert this image.');
    const url = URL.createObjectURL(blob); urls.add(url);
    message(row, file, `${w} × ${h} · JPEG · ${formatSize(blob.size)}`);
    const thumb = document.createElement('img'); thumb.className = 'thumb'; thumb.src = url; thumb.alt = '';
    const link = document.createElement('a'); link.className = 'download'; link.textContent = 'Download'; link.href = url; link.download = file.name.replace(/\.[^.]+$/, '') + '.jpg';
    row.prepend(thumb); row.append(link);
  } catch (error) {
    if (batch === generation) { row.classList.add('failed'); message(row, file, error.message || 'This image could not be read.'); }
  } finally {
    if (sourceURL) URL.revokeObjectURL(sourceURL);
    if (batch === generation) { pending--; update(); }
  }
}
let queue = Promise.resolve();
function add(files) { const batch = generation; for (const file of files) queue = queue.then(() => convert(file, batch)); }
$('choose').addEventListener('click', () => picker.click());
picker.addEventListener('change', () => { add(picker.files); picker.value = ''; });
window.addEventListener('dragover', event => event.preventDefault());
window.addEventListener('drop', event => event.preventDefault());
drop.addEventListener('dragover', event => { event.preventDefault(); drop.classList.add('over'); });
drop.addEventListener('dragleave', event => { if (!drop.contains(event.relatedTarget)) drop.classList.remove('over'); });
drop.addEventListener('drop', event => { event.preventDefault(); drop.classList.remove('over'); add(event.dataTransfer.files); });
$('clear').addEventListener('click', () => { generation++; for (const url of urls) URL.revokeObjectURL(url); urls.clear(); pending = total = 0; list.replaceChildren(); update(); });
window.addEventListener('pagehide', () => { for (const url of urls) URL.revokeObjectURL(url); });
