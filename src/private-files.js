/* Optional private file storage. All operations go through the authenticated
   Edge Function; neither a B2 credential nor a public file URL is exposed. */
(() => {
  'use strict';
  const auth = window.ORBIT_AUTH;
  const config = window.ORBIT_CONFIG || {};
  const panel = document.querySelector('#profile-files');
  if (!auth || !panel) return;
  const form = document.querySelector('#files-form');
  const input = document.querySelector('#files-input');
  const upload = document.querySelector('#files-upload');
  const status = document.querySelector('#files-status');
  const list = document.querySelector('#files-list');
  let generation = 0;
  let busy = false;
  function message(text) { status.textContent = text; }
  function currentUser() { return auth.snapshot().session?.user?.id || ''; }
  async function call(action, body, name) {
    const db = auth.client();
    if (!db || !currentUser()) throw new Error('Please sign in again.');
    const { data, error } = await db.auth.getSession();
    if (error || !data.session?.access_token || data.session.user.id !== currentUser()) throw new Error('Please sign in again.');
    const headers = { Authorization: 'Bearer ' + data.session.access_token, apikey: config.supabaseKey };
    if (name) headers['x-orbit-file-name'] = encodeURIComponent(name);
    if (action !== 'upload') headers['Content-Type'] = 'application/json';
    const response = await fetch(config.supabaseUrl + '/functions/v1/private-files?action=' + action, {
      method: 'POST', headers, body: action === 'upload' ? body : JSON.stringify(body || {}),
    });
    if (!response.ok) {
      let detail;
      try { detail = await response.json(); } catch {}
      throw new Error(detail?.error || 'Private files are unavailable. Please try again.');
    }
    return action === 'download' ? response.blob() : response.json();
  }
  function button(label, handler) {
    const el = document.createElement('button');
    el.type = 'button'; el.className = 'secondary-button'; el.textContent = label;
    el.addEventListener('click', handler); return el;
  }
  async function refresh() {
    const seq = ++generation; const user = currentUser();
    list.replaceChildren();
    if (!user) { message(''); return; }
    message('Loading files…');
    try {
      const result = await call('list');
      if (seq !== generation || currentUser() !== user) return;
      const files = result.files || [];
      files.sort((a, b) => b.uploadedAt - a.uploadedAt);
      message(files.length ? '' : 'No files uploaded yet.');
      files.forEach((file) => {
        const item = document.createElement('li');
        const title = document.createElement('span');
        title.textContent = file.name + ' (' + Math.ceil(file.size / 1024) + ' KB)';
        const actions = document.createElement('div');
        actions.append(button('Download', async () => {
          if (busy) return;
          busy = true; message('Downloading…');
          try {
            const blob = await call('download', { key: file.key });
            if (currentUser() !== user) return;
            const url = URL.createObjectURL(blob);
            const link = document.createElement('a'); link.href = url; link.download = file.name; link.click();
            setTimeout(() => URL.revokeObjectURL(url), 60000);
            message('Download started.');
          } catch (error) { if (currentUser() === user) message(error.message); }
          finally { busy = false; }
        }), button('Delete', async () => {
          if (busy || !confirm('Delete this file permanently?')) return;
          busy = true; message('Deleting…');
          try {
            await call('delete', { key: file.key });
            if (currentUser() === user) await refresh();
          } catch (error) { if (currentUser() === user) message(error.message); }
          finally { busy = false; }
        }));
        item.append(title, actions); list.append(item);
      });
    } catch (error) { if (seq === generation && currentUser() === user) message(error.message); }
  }
  panel.addEventListener('toggle', () => { if (panel.open) refresh(); });
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (busy) return;
    const file = input.files[0]; const user = currentUser();
    if (!file || !user) return;
    if (file.size > 3 * 1024 * 1024) { message('Files must be at most 3 MB.'); return; }
    if (!/\.(pdf|jpe?g|png)$/i.test(file.name)) { message('Choose a PDF, JPEG or PNG file.'); return; }
    busy = true; upload.disabled = true; message('Uploading…');
    try {
      await call('upload', file, file.name);
      if (currentUser() === user) { input.value = ''; await refresh(); }
    } catch (error) { if (currentUser() === user) message(error.message); }
    finally { busy = false; upload.disabled = false; }
  });
  let lastUser = currentUser();
  auth.subscribe(() => {
    const user = currentUser();
    if (user === lastUser) return;
    lastUser = user; ++generation; list.replaceChildren(); input.value = ''; message('');
    panel.open = false;
  });
})();
