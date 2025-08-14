const $ = (s) => document.querySelector(s);

function pill(cat){
  const cls = cat==='good'?'good':cat==='medium'?'medium':'bad';
  return `<span class="pill ${cls}">${cat}</span>`;
}

function toast(type, msg){
  const el = document.createElement('div');
  el.className = `alert ${type==='error' ? 'err' : 'ok'}`;
  el.textContent = msg;
  $("#alerts").prepend(el);
  setTimeout(() => el.remove(), 4500);
}

async function api(path, opts = {}){
  const res = await fetch(path, {
    headers: { 'Content-Type': 'application/json' },
    ...opts
  });
  let data = null;
  try { data = await res.json(); } catch {}
  if (!res.ok) throw new Error(`${res.status} ${res.statusText} ${data?.detail ?? ''}`.trim());
  return data;
}

async function withBusy(btn, fn){
  const original = btn.textContent;
  btn.disabled = true; btn.textContent = "Ejecutando…";
  try { await fn(); } finally { btn.disabled = false; btn.textContent = original; }
}

/* --- Acciones globales --- */
async function loadInitial(){
  await withBusy($("#btnLoad"), async () => {
    const r = await api('/load-initial', { method: 'POST' });
    toast('ok', `Cargados ${r.saved} registros`);
    await getReport(); await listRecords();
  });
}

async function improve(){
  await withBusy($("#btnImprove"), async () => {
    const r = await api('/improve', { method: 'POST' });
    const sweeps = r?.sweeps ?? 'n/a';
    const calls  = r?.improvement_calls ?? 'n/a';
    toast('ok', `Barridos: ${sweeps} · Llamadas mejora: ${calls}`);
    await getReport(); await listRecords();
  });
}

async function getReport(){
  const r = await api('/report').catch(() => null);
  const dist = r?.by_category || {};
  $("#reportBox").innerHTML =
    `<pre>${JSON.stringify(r ?? {}, null, 2)}</pre>` +
    `<div style="margin-top:6px">Distribución: ` +
    Object.entries(dist).map(([k, v]) => `${pill(k)} ${v}`).join(' · ') + `</div>`;
}

/* --- CRUD --- */
async function createRecord(){
  const v = Number($('#newValue').value);
  const c = $('#newCategory').value;
  if (Number.isNaN(v) || v < 0 || v > 100){ toast('error', 'Value debe ser 0–100'); return; }
  if (!['bad','medium','good'].includes(c)){ toast('error','Category inválida'); return; }

  await api('/records', {
    method: 'POST',
    body: JSON.stringify({ value: v, category: c })
  });
  toast('ok', 'Registro creado');
  $('#newValue').value = '';
  await listRecords(); await getReport();
}

async function editRecord(id){
  const rows = await api('/records');
  const row  = rows.find(r => Number(r.id) === Number(id));
  if (!row){ toast('error', 'Registro no encontrado'); return; }

  const nv = prompt('Nuevo value (0-100):', row.value);
  if (nv === null) return;
  const v = Number(nv);
  if (Number.isNaN(v) || v < 0 || v > 100){ toast('error', 'Value debe ser 0–100'); return; }

  const nc = prompt('Nueva category (bad|medium|good):', row.category);
  if (nc === null) return;
  const c = (nc || '').trim().toLowerCase();
  if (!['bad','medium','good'].includes(c)){ toast('error','Category inválida'); return; }

  await api(`/records/${id}`, {
    method: 'PUT',
    body: JSON.stringify({ value: v, category: c })
  });
  toast('ok', 'Registro actualizado');
  await listRecords(); await getReport();
}

async function deleteRecord(id){
  if (!confirm(`¿Eliminar registro #${id}?`)) return;
  await api(`/records/${id}`, { method: 'DELETE' });
  toast('ok', 'Registro eliminado');
  await listRecords(); await getReport();
}

async function deleteAll(){
  if(!confirm('¿Eliminar TODOS los registros? Esta acción no se puede deshacer.')) return;
  await api('/records', { method: 'DELETE' });
  toast('ok', 'Todos los registros eliminados');
  await listRecords(); await getReport();
}

/* --- Render tabla con acciones --- */
async function listRecords(){
  const rows = await api('/records').catch(() => []);
  const tb = $("#tbl tbody");
  tb.innerHTML = rows.map(r => (
    `<tr>
      <td>${r.id}</td>
      <td>${r.value}</td>
      <td>${pill(r.category)}</td>
      <td>${r.created_at}</td>
      <td>
        <button onclick="editRecord(${r.id})">Editar</button>
        <button onclick="deleteRecord(${r.id})" style="background:#ef4444">Eliminar</button>
      </td>
    </tr>`
  )).join('');
  $("#countBox").textContent = `${rows.length} registros`;
}

/* --- Enlaces de UI --- */
$("#btnLoad").addEventListener('click', loadInitial);
$("#btnImprove").addEventListener('click', improve);
$("#btnReport").addEventListener('click', getReport);
$("#btnList").addEventListener('click', listRecords);
$("#btnCreate").addEventListener('click', createRecord);
$("#btnPurge").addEventListener('click', deleteAll);

/* --- Auto-carga inicial --- */
getReport().then(listRecords);
