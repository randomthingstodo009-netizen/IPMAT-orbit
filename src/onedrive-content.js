/* Public OneDrive library and administrator controls. Graph credentials and
   private OneDrive URLs remain exclusively in the Edge Function. */
(() => {
  'use strict';
  const section = document.getElementById('onedrive-library');
  const list = document.getElementById('onedrive-public-list');
  if (!section || !list) return;
  const config = window.ORBIT_CONFIG || {};
  const base = /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(config.supabaseUrl || '') ? config.supabaseUrl : '';
  const key = config.supabaseKey || '';
  const endpoint = base ? base.replace(/\/$/, '') + '/functions/v1/onedrive-content' : '';
  const category = document.getElementById('onedrive-category');
  const count = document.getElementById('onedrive-count');
  const admin = document.getElementById('onedrive-admin');
  const adminList = document.getElementById('onedrive-admin-list');
  const status = document.getElementById('onedrive-admin-status');
  const connectButton = document.getElementById('onedrive-connect');
  const syncButton = document.getElementById('onedrive-sync');
  const statusCheckButton = document.createElement('button');
  statusCheckButton.type = 'button';
  statusCheckButton.className = 'secondary-button';
  statusCheckButton.textContent = 'Check OneDrive connection';
  status.parentNode.insertBefore(statusCheckButton, status);
  const folderSelect = document.getElementById('onedrive-upload-folder');
  const uploadForm = document.getElementById('onedrive-upload-form');
  const uploadButton = document.getElementById('onedrive-upload-button');
  const progress = document.getElementById('onedrive-upload-progress');
  const el = (tag, cls, text) => { const node = document.createElement(tag); if (cls) node.className = cls; if (text != null) node.textContent = text; return node; };
  let publicItems = [], adminItems = [], isAdmin = false, busy = false;
  const mimeExt = name => (String(name).split('.').pop() || '').toLowerCase();
  function session() { try { return window.ORBIT_AUTH?.snapshot?.().session || null; } catch { return null; } }
  async function request(action, options = {}, authenticated = false, query = '') {
    if (!endpoint) throw Error('OneDrive content is not configured yet.');
    const headers = { apikey: key, ...(options.headers || {}) };
    if (authenticated) {
      const token = session()?.access_token;
      if (!token) throw Error('Sign in to your authorized Orbit administrator account first.');
      headers.Authorization = 'Bearer ' + token;
    }
    const freshQuery = action === 'connect' ? '&_orbit_connect=' + Date.now() : '';
    const response = await fetch(endpoint + '?action=' + encodeURIComponent(action) + query + freshQuery, {
      ...options,
      ...(action === 'connect' ? { method: 'POST' } : {}),
      headers, credentials: 'omit', cache: 'no-store',
    });
    let body = null;
    try { body = await response.json(); } catch {}
    if (!response.ok) throw Error(body?.error || 'OneDrive request failed. Please retry.');
    return body;
  }
  function fileUrl(item) { return endpoint + '?action=file&id=' + encodeURIComponent(item.public_id) + (item.etag ? '&v=' + encodeURIComponent(item.etag) : ''); }
  function renderPublic() {
    list.replaceChildren();
    const selected = category.value;
    const shown = publicItems.filter(item => !selected || item.category === selected);
    count.textContent = shown.length + (shown.length === 1 ? ' resource' : ' resources');
    shown.forEach(item => {
      const card = el('article', 'onedrive-card');
      card.append(el('span', 'onedrive-card-category', item.category || 'General'));
      card.append(el('h3', '', item.name));
      const meta = [item.mime_type, Number(item.size_bytes) ? (Number(item.size_bytes) / 1048576).toFixed(Number(item.size_bytes) > 1048576 ? 1 : 2) + ' MB' : ''].filter(Boolean).join(' · ');
      if (meta) card.append(el('p', 'onedrive-card-meta', meta));
      const link = el('a', 'site-resource-link', mimeExt(item.name) === 'pdf' ? 'Open PDF' : 'Open resource');
      link.href = fileUrl(item); link.target = '_blank'; link.rel = 'noopener noreferrer';
      card.append(link); list.append(card);
    });
  }
  function addOptions(select, options, placeholder) {
    const selected = select.value;
    select.replaceChildren(new Option(placeholder, ''));
    options.forEach(value => select.add(new Option(value, value)));
    if ([...select.options].some(option => option.value === selected)) select.value = selected;
  }
  function renderAdmin() {
    adminList.replaceChildren();
    const folders = [...new Set(adminItems.filter(item => item.is_folder && !item.is_deleted).map(item => item.relative_path))].sort();
    addOptions(folderSelect, folders, 'Library root');
    adminItems.filter(item => !item.is_folder).forEach(item => {
      const row = el('div', 'onedrive-admin-row');
      const title = el('div', 'onedrive-admin-file');
      title.append(el('strong', '', item.name));
      title.append(el('span', '', item.relative_path + (item.is_deleted ? ' · deleted in OneDrive' : '')));
      const actions = el('div', 'onedrive-admin-row-actions');
      if (!item.is_deleted) {
        const toggle = el('button', 'text-button', item.is_published ? 'Unpublish' : 'Publish');
        toggle.type = 'button'; toggle.disabled = busy;
        toggle.addEventListener('click', async () => {
          try { busy = true; await request('publish', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ id: item.public_id, published: !item.is_published }) }, true); await loadAdmin(); await loadPublic(); setStatus('Publication updated.'); }
          catch (error) { setStatus(error.message, true); } finally { busy = false; }
        });
        const remove = el('button', 'text-button onedrive-delete', 'Delete'); remove.type = 'button'; remove.disabled = busy;
        remove.addEventListener('click', async () => {
          if (!window.confirm('Permanently move “' + item.name + '” to the OneDrive recycle bin? This removes it from Orbit once sync completes.')) return;
          try { busy = true; await request('delete', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ id: item.public_id, etag: item.etag || '', confirm: true }) }, true); await loadAdmin(); await loadPublic(); setStatus('File deleted from OneDrive.'); }
          catch (error) { setStatus(error.message, true); } finally { busy = false; }
        });
        actions.append(toggle, remove);
      }
      row.append(title, actions); adminList.append(row);
    });
    if (!adminItems.length) adminList.append(el('p', 'onedrive-card-meta', 'No OneDrive items found. Connect and sync the configured library.'));
  }
  function setStatus(message, failed = false) { status.textContent = message; status.dataset.state = failed ? 'error' : 'ok'; }
  async function loadPublic() {
    if (!endpoint || !key) return;
    const data = await request('catalog');
    publicItems = Array.isArray(data.items) ? data.items : [];
    const categories = [...new Set(publicItems.map(item => item.category || '').filter(Boolean))].sort((a, b) => a.localeCompare(b));
    addOptions(category, categories, 'All categories');
    if (publicItems.length) { section.hidden = false; renderPublic(); }
    else { section.hidden = !isAdmin; list.replaceChildren(); }
  }
  async function loadAdmin() {
    const data = await request('admin-list', {}, true);
    adminItems = Array.isArray(data.items) ? data.items : [];
    renderAdmin();
  }
  async function checkAdmin() {
    if (!endpoint || !key || !session()?.access_token) { isAdmin = false; admin.hidden = true; return; }
    try { isAdmin = !!(await request('admin-status', {}, true)).isAdmin; }
    catch { isAdmin = false; }
    admin.hidden = !isAdmin;
    if (isAdmin) {
      section.hidden = false;
      try { await loadAdmin(); } catch (error) { setStatus(error.message, true); }
    }
  }
  async function startUpload(file) {
    const types = { pdf: 'application/pdf', json: 'application/json', txt: 'text/plain', md: 'text/markdown', csv: 'text/csv', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', avif: 'image/avif', gif: 'image/gif', mp4: 'video/mp4', webm: 'video/webm', mp3: 'audio/mpeg', doc: 'application/msword', docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', xls: 'application/vnd.ms-excel', xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', ppt: 'application/vnd.ms-powerpoint', pptx: 'application/vnd.openxmlformats-officedocument.presentationml.presentation' };
    const mimeType = file.type || types[mimeExt(file.name)] || 'application/octet-stream';
    const start = await request('upload-start', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name: file.name, folder: folderSelect.value, size: file.size, mimeType }) }, true);
    const chunkBytes = Number(start.chunkBytes), sessionId = String(start.sessionId || '');
    if (!Number.isSafeInteger(chunkBytes) || chunkBytes < 1 || !/^[0-9a-f-]{36}$/i.test(sessionId)) throw Error('Upload session could not be created.');
    for (let offset = 0; offset < file.size; offset += chunkBytes) {
      const chunk = file.slice(offset, Math.min(file.size, offset + chunkBytes));
      await request('upload-chunk', { method: 'POST', headers: { 'Content-Type': 'application/octet-stream', 'x-orbit-chunk-start': String(offset) }, body: chunk }, true, '&id=' + encodeURIComponent(sessionId));
      progress.value = Math.round(Math.min(file.size, offset + chunk.size) / file.size * 100);
      setStatus('Uploading ' + progress.value + '%');
    }
  }
  category.addEventListener('change', renderPublic);
  connectButton.addEventListener('click', async () => {
    try { connectButton.disabled = true; const data = await request('connect', {}, true); if (!data.authorizeUrl || !/^https:\/\/login\.microsoftonline\.com\//.test(data.authorizeUrl)) throw Error('Microsoft authorization could not start.'); window.location.assign(data.authorizeUrl); }
    catch (error) { setStatus(error.message, true); connectButton.disabled = false; }
  });
  statusCheckButton.addEventListener('click', async () => {
    try {
      statusCheckButton.disabled = true;
      setStatus('Checking Microsoft connection and configured folder…');
      const result = await request('connection-status', {}, true);
      const messages = {
        microsoft_authorization_required: 'Microsoft is not connected yet. Choose Connect Microsoft account.',
        reauthorization_required: 'Microsoft authorization expired or was revoked. Choose Connect Microsoft account again.',
        configured_drive_mismatch: 'The connected Microsoft account does not own the configured OneDrive drive.',
        configured_root_unavailable: 'The configured OneDrive folder could not be opened. Check the root folder and Microsoft permissions.',
        configured_root_invalid: 'The configured OneDrive root is not a folder.',
        microsoft_account_unavailable: 'Microsoft Graph could not verify the account. Check the connection and retry.',
        provider_or_storage_error: 'The backend could not verify OneDrive. Check the secure function logs for the HTTP status and request ID.',
        backend_state_unavailable: 'Supabase could not read the private OneDrive connection state.',
      };
      setStatus(result.connected ? 'Connected: Microsoft account, drive, and configured folder verified.' :
        (result.missingConfiguration?.length ? 'Missing server configuration: ' + result.missingConfiguration.join(', ') : messages[result.reason] || 'OneDrive is not ready.'));
    } catch (error) { setStatus(error.message, true); }
    finally { statusCheckButton.disabled = false; }
  });
  syncButton.addEventListener('click', async () => {
    try { syncButton.disabled = true; setStatus('Syncing OneDrive…'); const result = await request('sync', { method: 'POST' }, true); await loadAdmin(); await loadPublic(); setStatus((result.processed || 0) + ' changes processed.'); }
    catch (error) { setStatus(error.message, true); }
    finally { syncButton.disabled = false; }
  });
  uploadForm.addEventListener('submit', async event => {
    event.preventDefault();
    const file = document.getElementById('onedrive-upload-file').files?.[0];
    if (!file || busy) return;
    busy = true; uploadButton.disabled = true; progress.hidden = false; progress.value = 0;
    try { await startUpload(file); await loadAdmin(); await loadPublic(); setStatus('Upload complete. The file is joining the live library now.'); uploadForm.reset(); }
    catch (error) { setStatus(error.message, true); }
    finally { busy = false; uploadButton.disabled = false; }
  });
  if (endpoint && key) {
    loadPublic().catch(() => { /* Keep existing site content available offline. */ });
    // A visible browser rechecks the OneDrive delta/catalog at a quiet cadence;
    // content updates appear without a site redeploy or a manual page refresh.
    window.setInterval(() => { if (!document.hidden) loadPublic().catch(() => {}); }, 60_000);
    document.addEventListener('visibilitychange', () => { if (!document.hidden) loadPublic().catch(() => {}); });
    const auth = window.ORBIT_AUTH;
    if (auth?.subscribe) auth.subscribe(() => { void checkAdmin(); });
    if (auth?.ready) void checkAdmin(); else auth?.init?.().then(() => checkAdmin()).catch(() => {});
    if (new URLSearchParams(location.search).get('onedrive') === 'connected') {
      history.replaceState(null, '', location.pathname + location.hash);
      setStatus('Microsoft account connected. Sync your library to discover files.');
    }
  }
})();
