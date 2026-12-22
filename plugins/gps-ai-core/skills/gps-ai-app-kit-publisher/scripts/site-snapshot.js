// GPS-AI Apps hub - live site snapshot (gps-ai-app-kit-publisher, reference 03, step 4.1)
// Run with Claude in Chrome's JavaScript tool on a tab open at https://apps.gps-ai.com.au/
// It follows every same-site page and picture link from the home page, builds a plain
// ("stored") zip inside the page with no outside library, downloads it to Downloads as
// GPS-AI-Apps-live-<yyyy-mm-dd>.zip and returns the file list as JSON.
// netlify.toml is not publicly readable, so it is never in the snapshot: add it from
// claude/APPS-HUB-SITE.md when building a deploy.
// If the tool does not wait for the result, read it afterwards with: JSON.stringify(window.__gpsSnap)

function gpsPathFor(urlPath) {
  // "/" -> "index.html"; "/follow-ups/" -> "follow-ups/index.html"; "/img/a.jpg" -> "img/a.jpg"
  let p = decodeURIComponent(urlPath.split('#')[0].split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  return p.replace(/^\/+/, '');
}

function gpsExtractLinks(html, pageUrl, origin) {
  const found = new Set();
  const patterns = [
    /\b(?:href|src)\s*=\s*["']([^"']+)["']/gi,
    /\bsrcset\s*=\s*["']([^"']+)["']/gi,
    /<meta[^>]+(?:property|name)\s*=\s*["'](?:og:image|twitter:image)["'][^>]*content\s*=\s*["']([^"']+)["']/gi,
    /url\(\s*["']?([^"')]+)["']?\s*\)/gi,
  ];
  for (const re of patterns) {
    let m;
    while ((m = re.exec(html)) !== null) {
      const raw = m[1];
      const parts = re.source.startsWith('\\bsrcset') ? raw.split(',').map(s => s.trim().split(/\s+/)[0]) : [raw];
      for (const part of parts) {
        if (!part || /^(mailto:|tel:|javascript:|data:|#)/i.test(part)) continue;
        let u;
        try { u = new URL(part, pageUrl); } catch (e) { continue; }
        if (u.origin !== origin) continue;
        found.add(u.pathname);
      }
    }
  }
  return [...found];
}

function gpsIsPage(urlPath) {
  return urlPath.endsWith('/') || /\.html?$/i.test(urlPath);
}

const GPS_CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
    t[n] = c >>> 0;
  }
  return t;
})();

function gpsCrc32(bytes) {
  let c = 0xFFFFFFFF;
  for (let i = 0; i < bytes.length; i++) c = GPS_CRC_TABLE[(c ^ bytes[i]) & 0xFF] ^ (c >>> 8);
  return (c ^ 0xFFFFFFFF) >>> 0;
}

function gpsBuildZip(files) {
  // files: [{path: "follow-ups/index.html", bytes: Uint8Array}] -> Uint8Array (stored zip)
  const enc = new TextEncoder();
  const chunks = [], central = [];
  let offset = 0;
  const u16 = v => [v & 0xFF, (v >>> 8) & 0xFF];
  const u32 = v => [v & 0xFF, (v >>> 8) & 0xFF, (v >>> 16) & 0xFF, (v >>> 24) & 0xFF];
  for (const f of files) {
    const name = enc.encode(f.path);
    const crc = gpsCrc32(f.bytes);
    const size = f.bytes.length;
    const local = new Uint8Array([
      ...u32(0x04034b50), ...u16(20), ...u16(0x0800), ...u16(0), ...u16(0), ...u16(0x21),
      ...u32(crc), ...u32(size), ...u32(size), ...u16(name.length), ...u16(0),
    ]);
    chunks.push(local, name, f.bytes);
    central.push(new Uint8Array([
      ...u32(0x02014b50), ...u16(20), ...u16(20), ...u16(0x0800), ...u16(0), ...u16(0), ...u16(0x21),
      ...u32(crc), ...u32(size), ...u32(size), ...u16(name.length), ...u16(0), ...u16(0),
      ...u16(0), ...u16(0), ...u32(0), ...u32(offset),
    ]), name);
    offset += local.length + name.length + size;
  }
  const centralSize = central.reduce((n, c) => n + c.length, 0);
  const end = new Uint8Array([
    ...u32(0x06054b50), ...u16(0), ...u16(0), ...u16(files.length), ...u16(files.length),
    ...u32(centralSize), ...u32(offset), ...u16(0),
  ]);
  const all = [...chunks, ...central, end];
  const out = new Uint8Array(all.reduce((n, c) => n + c.length, 0));
  let pos = 0;
  for (const c of all) { out.set(c, pos); pos += c.length; }
  return out;
}

async function gpsSnapshot(origin, fetchFn) {
  const queue = ['/'], seen = new Set(), files = [], problems = [];
  while (queue.length) {
    const urlPath = queue.shift();
    const path = gpsPathFor(urlPath);
    if (seen.has(path)) continue;
    seen.add(path);
    let res;
    try { res = await fetchFn(origin + urlPath, { cache: 'no-store' }); } catch (e) { problems.push(`${urlPath}: ${e}`); continue; }
    if (!res.ok) { problems.push(`${urlPath}: HTTP ${res.status}`); continue; }
    const bytes = new Uint8Array(await res.arrayBuffer());
    files.push({ path, bytes });
    if (gpsIsPage(urlPath)) {
      const html = new TextDecoder().decode(bytes);
      for (const link of gpsExtractLinks(html, origin + urlPath, origin)) {
        if (!seen.has(gpsPathFor(link))) queue.push(link);
      }
    }
  }
  files.sort((a, b) => a.path.localeCompare(b.path));
  return {
    files,
    zip: gpsBuildZip(files),
    manifest: { files: files.map(f => `${f.path} (${f.bytes.length} bytes)`), count: files.length, problems },
  };
}

// RUN (browser only; everything above is also loaded by the tests)
(async () => {
  const day = new Date().toLocaleDateString('en-CA', { timeZone: 'Australia/Perth' });
  const name = `GPS-AI-Apps-live-${day}.zip`;
  const r = await gpsSnapshot(location.origin, fetch.bind(window));
  const blob = new Blob([r.zip], { type: 'application/zip' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  window.__gpsSnap = { zip: name, ...r.manifest };
  return JSON.stringify(window.__gpsSnap);
})();
