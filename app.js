// 4th Edition Muster. Plain script, no build step and no dependencies.
// Data: data/rules.js, data/lists.js, data/guide.js and data/lists/<id>.js, written from the bok/ YAML by tools/build_data.py.
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const pretty = id => String(id).replace(/^[a-z0-9]+\./, '').replace(/-/g, ' ').replace(/^./, c => c.toUpperCase());
const SLOTS = ['HQ', 'Elites', 'Troops', 'Fast Attack', 'Heavy Support'];
const CHART = { standard: { HQ: [1, 2], Elites: [0, 3], Troops: [2, 6], 'Fast Attack': [0, 3], 'Heavy Support': [0, 3] }, patrol: { HQ: [0, 1], Elites: [0, 3], Troops: [1, 6], 'Fast Attack': [0, 3], 'Heavy Support': [0, 3] } };
const STORE = 'muster-preview-v1';

let A, RULES, LISTS, CORE = {}, U = {}, RULE = {}, GEAR = {}, state = { mode: 'standard', limit: 1500, list: 'space-marines', rosters: {}, entries: [], seq: 1, example: true };
const openGear = new Set();

// ---------- names and lookups
const nameOf = id => typeof id !== 'string' ? flatName(id) : (A.weapons[id]?.name || A.items[id]?.name || GEAR[id]?.name || U[id]?.name || pretty(id));
const flatName = x => x == null ? '' : typeof x === 'object' ? Object.values(x).filter(v => typeof v === 'string').map(pretty).join(' ') : String(x);
const names = a => (Array.isArray(a) ? a : a ? [a] : []).map(nameOf).join(' + ');
const num = v => typeof v === 'number' && isFinite(v) ? v : 0;
const flagged = p => p.upgrade_of || p.points_is_upgrade || p.upgrade_cost != null || p.additional_model || p.included || typeof p.points !== 'number';
const baseProfile = u => (u.profiles || []).find(p => !flagged(p) && p.points > 0) || u.profiles?.[0];
const slotOrder = () => [...SLOTS, ...new Set(A.units.map(u => u.slot).filter(x => !SLOTS.includes(x)))];
const sizeMin = u => u.size?.min ?? 1, sizeMax = u => u.size?.max ?? u.extra_models?.until_unit_size ?? 1;
const plain = u => !u.squad_points && !Array.isArray(u.composition) && !u.vehicle && (u.profiles || []).every(p => !flagged(p));
const multi = u => (u.profiles?.length || 0) > 1 && sizeMax(u) > 1 && plain(u);
const pickProfile = u => (u.profiles?.length || 0) > 1 && sizeMax(u) === 1 && plain(u);

// ---------- entries are built from model groups: e.m = [{n, p, o, g}], each group = n identical models
const isVeh = u => !!u.vehicle && !u.squad_points;
const canPick = u => plain(u) && (u.profiles?.length || 0) > 1;
const profIdx = (u, name) => (u.profiles || []).findIndex(p => p.name === name);
const baseIdx = u => Math.max(0, (u.profiles || []).indexOf(baseProfile(u)));
function newEntry(id, extra) {
  const u = U[id], e = { k: state.seq++, u: id, o: {}, g: {}, t: '', m: [] }, G = (n, p) => ({ n, p, o: {}, g: {} });
  if (multi(u)) {
    const ps = u.profiles, cheapest = ps.reduce((b, p, i) => num(p.points) < num(ps[b].points) ? i : b, ps.length - 1);
    const c = ps.map((_, i) => (i === 0 || sizeMin(u) > 1) ? 1 : 0), sum = () => c.reduce((a, b) => a + b, 0);
    if (sum() < sizeMin(u)) c[cheapest] += sizeMin(u) - sum();
    while (sum() > Math.max(sizeMin(u), 1)) { const i = c.findLastIndex((x, j) => j && x && j !== cheapest); if (i < 0) break; c[i]--; }
    c.forEach((n, i) => n && e.m.push(G(n, i)));
  } else e.m.push(G(canPick(u) ? 1 : Math.max(1, sizeMin(u)), canPick(u) ? 0 : baseIdx(u)));
  const comp = Array.isArray(u.composition) ? u.composition.map(c => ({ c, p: profIdx(u, typeof c?.profile === 'string' ? c.profile : c?.profile_one_of?.[0]) })) : [];
  if (comp.length && comp.every(x => x.p >= 0 && typeof x.c.min === 'number') && comp.some(x => x.c.min > 0)) {      // a printed make-up: "a Sergeant and nine Guardsmen"
    e.m = comp.filter(x => x.c.min > 0).map(x => G(x.c.min, x.p)); const short = sizeMin(u) - count(e);
    if (short > 0) (e.m.find((g, i) => { const c = comp.filter(x => x.c.min > 0)[i].c; return (c.max ?? c.min) > c.min; }) || e.m[e.m.length - 1]).n += short;
  }
  if (!e.m.length) e.m.push(G(1, 0));
  for (const o of u.options || []) if (o.required && !modelLevel(o, u) && optUI(o) === 'choices') e.o[o.id] = [0];
  return Object.assign(e, extra);
}
const count = e => e.m.reduce((a, g) => a + g.n, 0);
const profOf = (e, g) => U[e.u].profiles?.[g.p] || baseProfile(U[e.u]);

// ---------- options: unit-level (whole unit, vehicle) or model-level (shown inside each model group)
function gearGroups(o) {
  const out = []; if (o.list && typeof o.list !== 'string') return out;
  for (const [g, items] of Object.entries(A.armoury)) {
    if (o.list ? g !== o.list : /vehicle/.test(g)) continue;
    const list = items.filter(it => it.id && (!o.allowed || o.allowed.includes(it.id)));
    if (list.length) out.push([g, list]);
  }
  return out;
}
function optUI(o) {
  if (o.kind === 'retinue') return 'retinue';
  if (o.kind === 'armoury') return gearGroups(o).length ? 'gear' : 'text';
  if (o.choices?.length && o.choices.every(c => c && typeof c === 'object')) return (o.max_choices > 1 || o.max_choices === null) ? 'pick' : 'choices';
  if (o.points_per_model != null || o.points != null) return 'check';
  return 'text';
}
const modelLevel = (o, u) => !isVeh(u) && o.kind !== 'retinue' && o.kind !== 'vehicle' && !o.whole_unit && optUI(o) !== 'text' && (o.who === 'any' || (o.who && typeof o.who === 'object') || (o.kind === 'armoury' && !/vehicle/.test(o.list || '')));
const targetProfile = (o, u) => { const n = o.who?.named || o.applies_to || o.from_profile; return (canPick(u) || Array.isArray(u.composition)) && typeof n === 'string' && profIdx(u, n) >= 0 ? profIdx(u, n) : -1; };
const altProfiles = (u, p) => (Array.isArray(u.composition) ? u.composition : []).map(c => (c?.profile_one_of || []).map(n => profIdx(u, n)).filter(i => i >= 0)).find(a => a.includes(p)) || [];
const showsIn = (o, e, g) => { const t = targetProfile(o, U[e.u]); return t < 0 || t === g.p; };
function limitOf(o, e) {
  const w = o.who, u = U[e.u];
  if (!w || typeof w !== 'object') return Infinity;
  if (w.per_models) return Math.floor(count(e) / w.per_models) * (w.models || 1);
  if (w.models) return w.models;
  if (w.named) return targetProfile(o, u) >= 0 ? Infinity : 1;
  return Infinity;
}
const has = (o, h) => { const ui = optUI(o); return ui === 'gear' ? (h.g[o.id] || []).length > 0 : ui === 'check' ? !!h.o[o.id] : (h.o[o.id] || []).some(i => i >= 0); };
const usedBy = (o, e, except) => e.m.reduce((s, g) => s + (g !== except && has(o, g) ? g.n : 0), 0);
function gearCost(id, o, e, g) {
  const p = GEAR[id]?.points; if (!Array.isArray(p)) return num(p);
  const W = g ? (targetProfile(o, U[e.u]) < 0 && o.who?.named ? 1 : parseInt(profOf(e, g)?.W) || 1) : 1;
  return num(W >= 2 ? p[0] : (p[1] ?? p[0]));
}
function optCost(o, e, g) {            // g given: cost for ONE model of that group; otherwise the unit-level cost
  const h = g || e, v = h.o[o.id], ui = optUI(o), n = count(e);
  if (ui === 'check') return v ? (g ? num(o.points ?? o.points_per_model) : (o.points != null ? num(o.points) : num(o.points_per_model) * (o.who === 'all' ? n : 1))) : 0;
  if (ui === 'choices' || ui === 'pick') return (v || []).reduce((s, i) => { const c = o.choices[i]; return c ? s + num(c.points ?? c.points_per_model ?? U[c.unit]?.vehicle?.points) * (!g && (o.points_basis === 'per_model' || o.kind === 'vehicle' || (c.points == null && c.points_per_model != null && o.who === 'all')) ? n : 1) : s; }, 0);
  if (ui === 'gear') return (h.g[o.id] || []).reduce((s, id) => s + gearCost(id, o, e, g), 0);
  return 0;
}
function baseCost(e) {
  const u = U[e.u], n = count(e), pts = name => num((u.profiles || []).find(p => p.name === name)?.points);
  if (isVeh(u)) return num(u.vehicle.points) * n;
  if (u.free_models) return Math.max(0, n - freeModels(u)) * num(u.extra_models?.points_each);
  if (u.squad_points != null) {
    const x = u.extra_models, extra = Math.max(0, n - sizeMin(u));
    if (!x || !extra) return num(u.squad_points);
    const block = x.count || x.block;
    return num(u.squad_points) + (block ? Math.ceil(extra / block) * num(x.points) : extra * num(x.points_per_model ?? x.points_each ?? x.points));
  }
  const comp = Array.isArray(u.composition) && u.composition.every(c => c && typeof c.profile === 'string' && typeof c.min === 'number') ? u.composition : null;
  if (comp) {
    const fixed = comp.reduce((s, c) => s + c.min, 0), flex = comp.find(c => (c.max ?? c.min) > c.min) || comp[comp.length - 1];
    return comp.reduce((s, c) => s + c.min * pts(c.profile), 0) + Math.max(0, n - fixed) * pts(flex.profile);
  }
  return e.m.reduce((s, g) => s + g.n * num(profOf(e, g)?.points), 0);
}
const freeModels = u => state.entries.filter(x => (u.free_models.per_unit_of || []).includes(x.u)).length * (u.free_models.models_each || 1);
// ---------- platoons: a parent entry with sub-units that share its Force Organisation choice (e.par = the parent's key)
const subOf = u => [].concat(u.sub_unit_of || []).filter(x => typeof x === 'string');
const subsOf = e => state.entries.filter(x => x.par === e.k);
const parentOf = e => e.par != null ? state.entries.find(x => x.k === e.par) : null;
const slotOf = e => U[(parentOf(e) || e).u].slot;
const usesSlot = e => !e.ret && !parentOf(e) && U[e.u].uses_slot !== false && !U[e.u].slotless;
const subUnits = u => (u.platoon?.sub_units || []).filter(x => x && U[x.unit]);
function addUnit(id) {
  const u = U[id], host = [...state.entries].reverse().find(x => subOf(u).includes(x.u));
  state.entries.push(newEntry(id, host ? { par: host.k } : {}));
}
// ---------- choices made once for the whole army (vows, traits, doctrines)
const armyPicks = () => ((state.army ||= {})[state.list] ||= {});
const armyCost = () => (A.choices || []).reduce((s, g) => s + g.options.reduce((a, o) => a + ((armyPicks()[g.id] || []).includes(o.id) ? num(o.points) : 0), 0), 0);
function renderArmyChoices() {
  const el = $('#army-choices'); if (!el) return; const P = armyPicks();
  el.innerHTML = (A.choices || []).map(g => { const v = P[g.id] || [], on = g.options.filter(o => v.includes(o.id)), key = 'army:' + g.id;
    return `<details class="gear" data-key="${key}" ${openGear.has(key) ? 'open' : ''}><summary>${esc(g.title)}: ${on.length ? esc(on.map(o => o.title).join(', ')) : 'none'}${g.max > 1 ? ` <span class="note">(${on.length} of ${g.max})</span>` : ''}</summary><div class="gearlist one">` +
      g.options.map(o => `<label title="${esc(o.summary || '')}"><input type="checkbox" id="ac-${esc(g.id)}-${esc(o.id)}" data-ac="${esc(g.id)}" data-id="${esc(o.id)}" ${v.includes(o.id) ? 'checked' : ''} ${!v.includes(o.id) && g.max > 1 && v.length >= g.max ? 'disabled' : ''}> ${esc(o.title)} <span class="note num">${o.points != null ? '+' + o.points + ' pts' : esc(o.cost_text || '')}</span></label>`).join('') +
      `</div>${on.map(o => `<p class="note"><b>${esc(o.title)}.</b> ${esc(o.summary || '')}</p>`).join('')}${g.note ? `<p class="note">${esc(g.note)}</p>` : ''}</details>`; }).join('');
  el.previousElementSibling.hidden = el.hidden = !(A.choices || []).length;
}
const groupExtras = (e, g) => (U[e.u].options || []).reduce((s, o) => s + (modelLevel(o, U[e.u]) && showsIn(o, e, g) ? optCost(o, e, g) : 0), 0);
const transportCost = e => e.t ? num(U[e.t]?.vehicle?.points) : 0;
const entryCost = e => baseCost(e) + (U[e.u].options || []).reduce((s, o) => s + (modelLevel(o, U[e.u]) ? 0 : optCost(o, e)), 0) + e.m.reduce((s, g) => s + g.n * groupExtras(e, g), 0) + transportCost(e);
const total = () => state.entries.reduce((s, e) => s + entryCost(e), 0) + armyCost();

// ---------- labels
const ptsTxt = (p, each) => p == null ? '' : (p === 0 ? 'free' : `+${p} pts${each ? ' each' : ''}`);
function whoTxt(o) { const w = o.who; if (!w) return ''; if (w === 'all') return 'whole unit'; if (w === 'any') return 'any model'; if (w.named) return w.named; if (w.per_models) return `${w.models || 1} per ${w.per_models} models`; if (w.models) return w.models === 1 ? 'one model' : `up to ${w.models} models`; return ''; }
function choiceLabel(c, o) {
  const what = c.item ? nameOf(c.item) : c.items ? names(c.items) : c.unit ? nameOf(c.unit) : c.takes ? names(c.takes) : (c.name || c.text || (c.id && pretty(c.id)) || flatName(c) || 'option');
  if (o.kind === 'vehicle') return `${what} (${num(c.points ?? U[c.unit]?.vehicle?.points)} pts${o.points_basis === 'per_model' || c.unit ? ' each' : ''})`;
  return `${what} (${ptsTxt(c.points ?? c.points_per_model, c.points == null && c.points_per_model != null) || 'no cost'})`;
}
function optWhat(o) {
  const what = o.takes ? names(o.takes) : (o.becomes ? `becomes ${typeof o.becomes === 'string' ? pretty(o.becomes) : pretty(o.id)}` : pretty(o.id));
  const t = what + (o.gives_up?.length ? ` in place of ${names(o.gives_up).toLowerCase()}` : ''); return t[0].toUpperCase() + t.slice(1);
}
function optLabel(o) { const who = whoTxt(o), t = `${who ? who + ': ' : ''}${optWhat(o)}`; return t[0].toUpperCase() + t.slice(1); }
function optSentence(o) {
  const ui = optUI(o);
  if (ui === 'gear') return `${whoTxt(o) && o.who !== 'all' ? whoTxt(o)[0].toUpperCase() + whoTxt(o).slice(1) + ' may' : 'May'} take items from the ${/vehicle/.test(o.list || '') ? 'vehicle upgrades list' : 'Armoury'}.`;
  if (ui === 'retinue') return `May be accompanied by: ${(o.choices || []).map(c => nameOf(c.unit)).join(' or ') || nameOf(o.unit || o.id)}.`;
  if (ui === 'pick') return `${o.text || optLabel(o)}: ${o.choices.map(c => choiceLabel(c, o)).join(', ')}.`;
  if (ui === 'choices') return `${optLabel(o)}: ${o.choices.map(c => choiceLabel(c, o)).join(', ')}.`;
  if (ui === 'text') return flatName(o.text || o.note || o.effect) || pretty(o.id);
  return `${optLabel(o)}, ${ptsTxt(o.points ?? o.points_per_model, o.points == null)}.`;
}

// ---------- builder rendering
const statBlock = p => `<span class="stat">${['WS', 'BS', 'S', 'T', 'W', 'I', 'A', 'Ld', 'Sv'].map(k => `<span>${k}<b>${esc(p[k] ?? '-')}</b></span>`).join('')}</span>`;
const vehBlock = v => `<span class="stat">${[['Front', 'front'], ['Side', 'side'], ['Rear', 'rear'], ['BS', 'BS']].map(([l, k]) => `<span>${l}<b>${esc(v[k] ?? '-')}</b></span>`).join('')}</span>`;
function renderOption(o, e, gi) {
  const g = gi == null ? null : e.m[gi], h = g || e, ui = optUI(o), id = `e${e.k}-${gi ?? 'u'}-${o.id}`, d = `data-k="${e.k}" data-o="${esc(o.id)}"${g ? ` data-gi="${gi}"` : ''}`;
  const lim = g ? limitOf(o, e) : Infinity, left = lim - usedBy(o, e, g), limTxt = isFinite(lim) ? ` <span class="note">(${lim === 1 ? 'one model in the unit' : 'up to ' + lim + ' models'}${!has(o, h) && left <= 0 ? ', already taken' : ''})</span>` : '';
  const off = g && !has(o, h) && left <= 0 ? 'disabled' : '', each = g && g.n > 1 ? ' each' : '';
  if (ui === 'check') { const p = g ? num(o.points ?? o.points_per_model) : (o.points ?? o.points_per_model); return `<div class="row"><label><input type="checkbox" id="${id}" ${d} data-t="check" ${h.o[o.id] ? 'checked' : ''} ${off}> ${esc(g ? (o.who?.named ? o.who.named + ': ' : '') + optWhat(o) : optLabel(o))} <span class="note num">${ptsTxt(p, g ? g.n > 1 : (o.points == null && o.who === 'all'))}</span>${limTxt}</label></div>`; }
  if (ui === 'choices') { const v = h.o[o.id] || []; return `<div class="row"><label>${esc((g && o.who?.named ? o.who.named + ': ' : '') + pretty(o.id))}${!g && whoTxt(o) ? ` <span class="note">(${esc(whoTxt(o))})</span>` : ''} <select id="${id}" ${d} data-t="choice" ${off}><option value="-1">None</option>${o.choices.map((c, j) => `<option value="${j}" ${v[0] === j ? 'selected' : ''}>${esc(choiceLabel(c, o).replace(/\)$/, each + ')'))}</option>`).join('')}</select></label>${limTxt}</div>`; }
  if (ui === 'pick') {
    const v = h.o[o.id] || [], max = o.max_choices || o.choices.length;
    return `<div class="row"><span>${esc(o.text || pretty(o.id))} <span class="note">(${v.length} of up to ${max})</span>${limTxt}</span></div><div class="row" style="padding-left:14px">` + o.choices.map((c, j) =>
      `<label><input type="checkbox" id="${id}-${j}" ${d} data-t="pick" data-i="${j}" ${v.includes(j) ? 'checked' : ''} ${off || (!v.includes(j) && v.length >= max ? 'disabled' : '')}> ${esc(choiceLabel(c, o))}</label>`).join('') + `</div>`;
  }
  if (ui === 'retinue') { const list = o.choices?.length ? o.choices.map(c => c.unit) : [o.unit].filter(Boolean); return `<div class="row"><span class="note">Retinue (no slot used):</span>${list.filter(x => U[x]).map(x => `<button class="btn" data-addret="${esc(x)}">Add ${esc(U[x].name)}</button>`).join('')}</div>`; }
  if (ui === 'gear') {
    const chosen = h.g[o.id] || [], key = `${e.k}:${gi ?? 'u'}:${o.id}`, groups = gearGroups(o), cost = chosen.reduce((s, x) => s + gearCost(x, o, e, g), 0);
    const label = /vehicle/.test(o.list || '') ? 'Vehicle upgrades' : (o.list && o.list !== 'wargear' ? pretty(o.list.replace(/_/g, '-')) : 'Armoury');
    return `<details class="gear" data-key="${key}" ${openGear.has(key) ? 'open' : ''}><summary>${esc(label)}: ${chosen.length ? esc(names(chosen)) : 'nothing taken'} <span class="note num">${cost ? '+' + cost + ' pts' + each : ''}</span>${limTxt}</summary><div class="gearlist">` +
      groups.map(([gr, items]) => `<div class="gh">${esc(pretty(gr.replace(/_/g, '-')))}</div>` + items.map(it => `<label><input type="checkbox" id="${id}-${esc(it.id)}" ${d} data-t="gear" data-g="${esc(it.id)}" ${chosen.includes(it.id) ? 'checked' : ''} ${off}> ${esc(it.name)} <span class="note num">${gearCost(it.id, o, e, g)}</span></label>`).join('')).join('') + `</div></details>`;
  }
  return `<div class="note">${esc(optSentence(o))}</div>`;
}
function entryProblems(e) {
  const u = U[e.u], n = count(e), out = [], sizes = u.size?.allowed || u.size?.sizes_allowed;
  if (n < sizeMin(u) || n > sizeMax(u)) out.push(`${u.name}: ${n} models, allowed ${sizeMin(u)}-${sizeMax(u)}`);
  else if (Array.isArray(sizes) && !sizes.includes(n)) out.push(`${u.name}: ${n} models, allowed sizes are ${sizes.join(' or ')}`);
  for (const o of u.options || []) if (modelLevel(o, u)) { const lim = limitOf(o, e), used = usedBy(o, e); if (used > lim) out.push(`${u.name}: ${used} models have ${pretty(o.id).toLowerCase()}, the limit is ${lim}`); }
  for (const t of Array.isArray(u.transport) ? u.transport : []) if (t && t.unit === e.t && t.requires?.size_max && n > t.requires.size_max) out.push(`${u.name}: a ${U[e.t].name} carries at most ${t.requires.size_max}`);
  return out;
}
function renderGroup(e, gi) {
  const u = U[e.u], g = e.m[gi], p = profOf(e, g), opts = (u.options || []).filter(o => modelLevel(o, u) && showsIn(o, e, g)), extra = groupExtras(e, g);
  const priced = plain(u), each = (priced ? num(p?.points) : 0) + extra;
  const alts = altProfiles(u, g.p);
  const who = canPick(u) || alts.length > 1 ? `<select id="e${e.k}-${gi}-p" data-k="${e.k}" data-gi="${gi}" data-t="prof" aria-label="Model type">${u.profiles.map((x, i) => !alts.length || alts.includes(i) ? `<option value="${i}" ${g.p === i ? 'selected' : ''}>${esc(x.name)} (${num(x.points)} pts)</option>` : '').join('')}</select>` : `<b>${esc(p?.name || u.name)}</b>`;
  return `<div class="grp"><div class="row"><label><input type="number" id="e${e.k}-${gi}-n" data-k="${e.k}" data-gi="${gi}" data-t="n" min="1" max="${sizeMax(u)}" value="${g.n}" aria-label="Number of models"> &times;</label> ${who}${p ? statBlock(p) : ''}
    <span class="note num">${priced || extra ? `${priced ? '' : '+'}${each} pts${g.n > 1 ? ' each' : ''}` : ''}</span>
    ${g.n > 1 && opts.length ? `<button class="btn sm" data-split="${e.k}:${gi}" title="Give one of these models its own equipment">Split off one</button>` : ''}${e.m.length > 1 ? `<button class="x" data-delg="${e.k}:${gi}" aria-label="Remove these models">&times;</button>` : ''}</div>
    ${opts.map(o => renderOption(o, e, gi)).join('')}</div>`;
}
function renderEntry(e) {
  const u = U[e.u], bad = entryProblems(e).length, veh = isVeh(u), n = count(e);
  const unitOpts = (u.options || []).filter(o => !modelLevel(o, u));
  const tr = (Array.isArray(u.transport) ? u.transport : []).filter(t => t && U[t.unit]);
  const transport = tr.length ? `<div class="row"><label>Dedicated transport <select id="e${e.k}-t" data-k="${e.k}" data-t="transport"><option value="">None</option>${tr.map(t => `<option value="${esc(t.unit)}" ${e.t === t.unit ? 'selected' : ''}>${esc(U[t.unit].name)} (+${U[t.unit].vehicle?.points ?? 0} pts)</option>`).join('')}</select></label></div>` : '';
  const subs = subUnits(u).length ? `<div class="row"><span class="note">Part of this choice (no extra slot):</span>${subUnits(u).map(x => `<button class="btn" data-addsub="${e.k}:${esc(x.unit)}">Add ${esc(U[x.unit].name)}</button>`).join('')}</div>` : '';
  const prov = [u.free_models ? `${Math.min(n, freeModels(u))} of these models are free (one for each qualifying squad in the roster); the rest cost ${num(u.extra_models?.points_each)} points each.` : '', u.based_on && u.based_on !== u.name ? `Built on the ${u.based_on} entry of ${A.faction.built_on}.` : '', u.from_parent ? `Taken unchanged from ${u.from_parent}.` : '', u.not_applied?.length ? `This list also changes: ${u.not_applied.map(k => pretty(k.replace(/_/g, '-')).toLowerCase()).join(', ')}. Not applied here; see the datasheet notes.` : ''].filter(Boolean).map(t => `<div class="note">${esc(t)}</div>`).join('');
  const rules = (u.rules || []).filter(r => typeof r === 'string' && RULE[r]).map(r => `<button class="chip" data-rule="${esc(r)}">${esc(RULE[r].title)}</button>`).join(' ');
  const models = veh ? (sizeMax(u) > 1 ? `<div class="row"><label>Vehicles <input type="number" id="e${e.k}-0-n" data-k="${e.k}" data-gi="0" data-t="n" min="${sizeMin(u)}" max="${sizeMax(u)}" value="${e.m[0].n}"></label><span class="note">${esc(u.size?.text || '')}</span></div>` : '')
    : `<div class="row"><span class="cap">Models</span><span class="note num">${n}${sizeMax(u) > 1 ? ` of ${sizeMin(u)}-${sizeMax(u)}` : ''}</span><span class="note">${esc(u.size?.text || '')}</span>${u.squad_points != null ? `<span class="note num">${baseCost(e)} pts for the squad</span>` : ''}${n < sizeMax(u) ? `<button class="btn sm" data-addg="${e.k}">Add a model</button>` : ''}</div>${e.m.map((_, i) => renderGroup(e, i)).join('')}`;
  return `<article class="entry ${bad ? 'bad' : ''} ${parentOf(e) ? 'sub' : ''}"><header><h4>${esc(u.name)}${e.ret ? ' <span class="cap">retinue</span>' : ''}${parentOf(e) ? ` <span class="cap">part of ${esc(U[parentOf(e).u].name)}</span>` : ''}</h4>${veh ? vehBlock(u.vehicle) : ''}<span class="pts num">${entryCost(e)} pts</span><button class="x" data-del="${e.k}" aria-label="Remove ${esc(u.name)}">&times;</button></header>
  <div class="body">${u.equipment?.length ? `<div class="note">${veh ? 'Carries' : 'Every model carries'}: ${esc(names(u.equipment))}</div>` : ''}${models}${unitOpts.length ? `<div class="unitopts">${veh ? '' : '<span class="cap">Whole unit</span>'}${unitOpts.map(o => renderOption(o, e)).join('')}</div>` : ''}${transport}${subs}${prov}${rules ? `<div class="row">${rules}</div>` : ''}</div></article>`;
}
function renderRoster() {
  const by = {};
  for (const e of state.entries) if (!parentOf(e)) { (by[U[e.u].slot] ||= []).push(e); by[U[e.u].slot].push(...subsOf(e)); }
  const order = slotOrder();
  $('#roster').innerHTML = state.entries.length ? order.filter(s => by[s]).map(s => `<h3 class="slot-h">${esc(s)}<span class="num note">${by[s].reduce((a, e) => a + entryCost(e), 0)} pts</span></h3>` + by[s].map(renderEntry).join('')).join('') : `<div class="empty">Nothing mustered yet. Add units from the catalogue${state.list === 'space-marines' ? ', or load the example army' : ''}.</div>`;
  $('#roster-label').textContent = state.example && state.entries.length ? 'Roster · example army, edit freely' : 'Roster · ' + A.faction.name;
  renderArmyChoices(); renderDocket(); save();
}
function checks() {
  const out = [], chart = CHART[state.mode], t = total(), cnt = Object.fromEntries(SLOTS.map(s => [s, 0]));
  for (const e of state.entries) if (usesSlot(e) && cnt[U[e.u].slot] != null) cnt[U[e.u].slot]++;
  out.push(t > state.limit ? ['crit', `${t - state.limit} points over the ${state.limit} limit`] : ['ok', `${state.limit - t} points left`]);
  let fo = true;
  for (const s of SLOTS) { const [lo, hi] = chart[s]; if (cnt[s] < lo) { fo = false; out.push(['crit', `${s}: needs at least ${lo}, has ${cnt[s]}`]); } if (state.mode === 'standard' || s === 'HQ') if (cnt[s] > hi) { fo = false; out.push(['crit', `${s}: at most ${hi}, has ${cnt[s]}`]); } }
  if (fo) out.push(['ok', state.mode === 'patrol' ? 'Combat Patrol selection met (one Troops, at most one HQ)' : 'Standard Force Organisation chart met']);
  for (const e of state.entries) for (const p of entryProblems(e)) out.push(['crit', p]);
  for (const e of state.entries) {
    const u = U[e.u], subs = subsOf(e);
    for (const x of subUnits(u)) { const c = subs.filter(y => y.u === x.unit).length, lo = x.min || 0, hi = x.max ?? Infinity; if (c < lo || c > hi) out.push(['crit', `${u.name}: ${c} ${U[x.unit].name}, needs ${lo}${hi === lo ? '' : '-' + hi}`]); }
    const tot = u.platoon?.sub_units_total; if (tot && subUnits(u).length && (subs.length < (tot.min || 0) || subs.length > (tot.max ?? Infinity))) out.push(['crit', `${u.name}: ${subs.length} attached squads, needs ${tot.min || 0}-${tot.max}`]);
    if (subOf(u).some(x => U[x]) && !parentOf(e)) out.push(['warn', `${u.name} is bought as part of a ${subOf(u).filter(x => U[x]).map(x => U[x].name).join(' or ')}`]);
  }
  const per = {}; for (const e of state.entries) per[e.u] = (per[e.u] || 0) + 1;
  for (const u of A.units) { const m = /^(\d+)(?:-(\d+)|(\+))?$/.exec(String(u.limit ?? '')); if (!m || u.sub_unit_of) continue; const lo = +m[1], hi = m[3] ? Infinity : +(m[2] ?? m[1]), c = per[u.id] || 0;
    if (c > hi) out.push(['crit', `${u.name}: at most ${hi} in the army, has ${c}`]); else if (c < lo && state.entries.length) out.push(['warn', `${u.name}: the list requires ${lo === hi ? lo : 'at least ' + lo}`]); }
  for (const g of A.choices || []) { const v = armyPicks()[g.id] || []; if (g.max && v.length > g.max) out.push(['crit', `${g.title}: ${v.length} chosen, at most ${g.max}`]); }
  const seen = {}, cap = A.armoury_rules?.wargear_points_cap, isWargear = id => Object.entries(A.armoury).some(([g, items]) => !/weapon|vehicle/.test(g) && items.some(x => x.id === id));
  for (const e of state.entries) { const u = U[e.u]; if (u.special_character || u.unique) { if (seen[e.u]) out.push(['crit', `${u.name} is unique and appears twice`]); seen[e.u] = 1; } }
  if (cap) for (const e of state.entries) for (const g of e.m) { const w = (U[e.u].options || []).filter(o => optUI(o) === 'gear' && modelLevel(o, U[e.u])).reduce((s, o) => s + (g.g[o.id] || []).filter(isWargear).reduce((a, id) => a + gearCost(id, o, e, g), 0), 0); if (w > cap) out.push(['warn', `${U[e.u].name}: a model carries ${w} points of wargear, the cap is ${cap}`]); }
  if (state.mode === 'patrol') for (const e of state.entries) {
    const u = U[e.u], ps = isVeh(u) ? [] : e.m.map(g => profOf(e, g)).filter(Boolean), gear = e.m.flatMap(g => Object.values(g.g).flat());
    if (u.special_character) out.push(['crit', `${u.name}: no special characters in Combat Patrol`]);
    if (ps.some(p => parseInt(p.W) > 2)) out.push(['crit', `${u.name}: no model with more than 2 Wounds`]);
    if (ps.some(p => String(p.Sv).startsWith('2+')) || gear.includes('terminator-armour') || gear.includes('artificer-armour')) out.push(['crit', `${u.name}: no 2+ saves`]);
    for (const v of [u.vehicle, e.t && U[e.t].vehicle].filter(Boolean)) { const sum = (+v.front || 0) + (+v.side || 0) + (+v.rear || 0); if (sum > 33) out.push(['crit', `${v === u.vehicle ? u.name : U[e.t].name}: armour total ${sum}, the limit is 33`]); }
    if ((u.equipment || []).some(id => A.weapons[id]?.group === 'ordnance')) out.push(['crit', `${u.name}: no ordnance weapons`]);
  }
  return { out, cnt };
}
function renderDocket() {
  const t = total(), { out, cnt } = checks(), chart = CHART[state.mode];
  $('#total').textContent = t; $('#of').textContent = `/ ${state.limit}`;
  const bar = $('#bar'); bar.classList.toggle('over', t > state.limit); bar.firstElementChild.style.width = Math.min(100, t / state.limit * 100) + '%';
  $('#slots').innerHTML = SLOTS.map(s => { const [lo, hi] = chart[s], n = cnt[s], boxes = Math.max(hi, n); return `<div><span>${s}</span><span class="pips" role="img" aria-label="${n} of ${hi}, ${lo} required">${Array.from({ length: boxes }, (_, i) => `<i class="${i < lo ? 'req ' : ''}${i < n ? (i >= hi && (state.mode === 'standard' || s === 'HQ') ? 'over' : 'on') : ''}"></i>`).join('')}</span></div>`; }).join('');
  $('#checks').innerHTML = out.map(([k, m]) => `<li class="${k === 'ok' ? '' : k}">${esc(m)}</li>`).join('');
  document.querySelectorAll('.modes button').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === state.mode && +b.dataset.limit === state.limit));
}
function renderCatalogue() {
  const order = slotOrder();
  $('#catalogue').innerHTML = order.map(s => { const us = A.units.filter(u => u.slot === s); return us.length ? `<h3>${esc(s)}</h3><ul>${us.map(u => `<li><button class="add" data-add="${esc(u.id)}"><span>${esc(u.name)}</span><small class="num">${u.squad_points ?? (u.vehicle ? (u.vehicle.points ?? '') : (baseProfile(u)?.points ?? ''))}</small></button></li>`).join('')}</ul>` : ''; }).join('');
}
function picked(o, h) { const ui = optUI(o), v = h.o[o.id]; if (ui === 'check' && v) return [o.takes ? names(o.takes) : pretty(o.id)]; if (ui === 'choices' || ui === 'pick') return (v || []).filter(i => o.choices[i]).map(i => choiceLabel(o.choices[i], o).replace(/ \(.*\)$/, '')); if (ui === 'gear') return (h.g[o.id] || []).map(nameOf); return []; }
function rosterText() {
  const lines = [`${A.faction.name}: ${total()} / ${state.limit} points${state.mode === 'patrol' ? ' (Combat Patrol)' : ''}`, ''];
  for (const g of A.choices || []) { const on = g.options.filter(o => (armyPicks()[g.id] || []).includes(o.id)); if (on.length) lines.push(`${g.title}: ${on.map(o => o.title + (o.points ? ` (${o.points} pts)` : '')).join(', ')}`, ''); }
  for (const s of slotOrder()) for (const e of state.entries.filter(x => slotOf(x) === s)) {
    const u = U[e.u], unit = (u.options || []).filter(o => !modelLevel(o, u)).flatMap(o => picked(o, e));
    lines.push(`[${s}] ${u.name}${e.ret ? ' (retinue)' : ''}${parentOf(e) ? ` (part of ${U[parentOf(e).u].name})` : ''}: ${entryCost(e)} pts`);
    if (!isVeh(u)) for (const g of e.m) { const bits = (u.options || []).filter(o => modelLevel(o, u)).flatMap(o => picked(o, g)); lines.push(`    ${g.n} x ${profOf(e, g)?.name || u.name}${bits.length ? ': ' + bits.join(', ') : ''}`); }
    else if (e.m[0].n > 1) lines.push(`    ${e.m[0].n} vehicles`);
    if (unit.length) lines.push(`    Whole unit: ${unit.join(', ')}`);
    if (e.t) lines.push(`    Transport: ${U[e.t].name}`);
  }
  return lines.join('\n');
}
function exampleArmy() {
  if (state.list !== 'space-marines') return [];
  const pick = (u, oid, name) => { const o = (u.options || []).find(x => x.id === oid); const i = o?.choices?.findIndex(c => c.item === name || c.items?.includes(name)); return i >= 0 ? [i] : []; };
  const squad = (id, n, lone = {}) => { if (!U[id]) return null; const e = newEntry(id), u = U[id], solo = Object.entries(lone); e.m = [{ n: n - solo.length, p: baseIdx(u), o: {}, g: {} }, ...solo.map(([oid, name]) => ({ n: 1, p: baseIdx(u), o: { [oid]: pick(u, oid, name) }, g: {} }))]; return e; };
  const one = (id, f) => { if (!U[id]) return null; const e = newEntry(id); f && f(e, U[id]); return e; };
  return [
    one('commander', e => { e.m[0].p = 1; e.m[0].g.armoury = ['power-weapon', 'bolt-pistol', 'frag-grenades'].filter(x => GEAR[x]); }),
    Object.assign(squad('tactical-squad', 10, { 'heavy-weapon': 'missile-launcher', 'special-weapon': 'plasma-gun' }) || {}, { t: 'rhino' }),
    one('tactical-squad', (e, u) => { Object.assign(e, squad('tactical-squad', 10, { 'heavy-weapon': 'lascannon', 'special-weapon': 'flamer' }), { k: e.k }); e.o['frag-grenades'] = true; }),
    squad('scout-squad', 5, { 'scout-weapon': 'sniper-rifle' }),
    squad('terminator-squad', 5, { 'heavy-weapon': 'assault-cannon' }),
    one('dreadnought'),
    squad('assault-squad', 8),
    one('predator-annihilator', (e, u) => { e.o.sponsons = pick(u, 'sponsons', 'heavy-bolter'); }),
    squad('devastator-squad', 6),
  ].filter(e => e && e.u);
}

// ---------- datasheets
function renderSheets() {
  const q = $('#unit-q').value.trim().toLowerCase();
  const us = A.units.filter(u => !q || JSON.stringify([u.name, u.slot, u.equipment, (u.rules || []).map(r => RULE[r]?.title), u.equipment, (u.options || []).map(optSentence)]).toLowerCase().includes(q));
  $('#unit-count').textContent = `${us.length} of ${A.units.length} entries`;
  $('#sheets').innerHTML = us.map(u => {
    const prof = u.vehicle ? `<table><tr><th>Vehicle</th><th class="n">Pts</th><th class="n">Front</th><th class="n">Side</th><th class="n">Rear</th><th class="n">BS</th></tr><tr><td>${esc(u.name)}<div class="note">${esc((u.vehicle.type || []).join(', '))}</div></td><td class="n">${u.vehicle.points ?? ''}</td><td class="n">${u.vehicle.front ?? ''}</td><td class="n">${u.vehicle.side ?? ''}</td><td class="n">${u.vehicle.rear ?? ''}</td><td class="n">${u.vehicle.BS ?? ''}</td></tr></table>`
      : u.profiles?.length ? `<table><tr><th></th><th class="n">Pts</th>${['WS', 'BS', 'S', 'T', 'W', 'I', 'A', 'Ld', 'Sv'].map(k => `<th class="n">${k}</th>`).join('')}</tr>${u.profiles.map(p => `<tr><td>${esc(p.name)}</td><td class="n">${p.points ?? (p.upgrade_cost != null ? '+' + p.upgrade_cost : '')}</td>${['WS', 'BS', 'S', 'T', 'W', 'I', 'A', 'Ld', 'Sv'].map(k => `<td class="n">${esc(p[k] ?? '-')}</td>`).join('')}</tr>`).join('')}</table>` : '';
    const ids = new Set(u.equipment || []);
    for (const o of u.options || []) { (o.takes || []).forEach(x => ids.add(x)); (o.choices || []).forEach(c => { c.item && ids.add(c.item); (c.items || []).forEach(x => ids.add(x)); }); }
    const ws = [...ids].map(x => A.weapons[x]).filter(Boolean).flatMap(w => w.modes ? w.modes.map(m => ({ ...w, ...m, name: `${w.name} (${m.name})` })) : [w]).filter(w => w.range != null);
    const wt = ws.length ? `<table><tr><th>Weapon</th><th class="n">Range</th><th class="n">S</th><th class="n">AP</th><th>Type</th></tr>${ws.map(w => `<tr><td>${esc(w.name)}</td><td class="n">${esc(w.range)}${typeof w.range === 'number' ? '"' : ''}</td><td class="n">${esc(w.S ?? '-')}</td><td class="n">${esc(w.AP ?? '-')}</td><td>${esc(w.type || '')}${w.twin ? ', twin-linked' : ''}</td></tr>`).join('')}</table>` : '';
    const rules = (u.rules || []).filter(r => typeof r === 'string' && RULE[r]).map(r => `<button class="chip" data-rule="${esc(r)}">${esc(RULE[r].title)}</button>`).join(' ');
    return `<article class="sheet"><div class="meta"><span class="cap">${esc(u.slot)}${u.special_character ? ' · special character' : ''}</span><span class="cap">Codex p. ${esc(u.page ?? '')}</span></div><h3>${esc(u.name)}</h3>${u.epithet ? `<div class="note">${esc(u.epithet)}</div>` : ''}
    <div class="tbl">${prof}</div>${u.squad_points != null ? `<div class="note num">${u.squad_points} points for the squad</div>` : ''}${u.size?.text ? `<div class="note">${esc(u.size.text)}</div>` : ''}${u.equipment?.length ? `<div><span class="cap">Carries</span> ${esc(names(u.equipment))}</div>` : ''}
    ${wt ? `<div class="tbl">${wt}</div>` : ''}${u.options?.length ? `<div><span class="cap">Options</span><ul>${u.options.map(o => `<li>${esc(optSentence(o))}</li>`).join('')}</ul></div>` : ''}
    ${u.transport?.length ? `<div><span class="cap">Transport</span> ${esc((Array.isArray(u.transport) ? u.transport : []).map(t => nameOf(t.unit) + (t.requires?.size_max ? ` (squads of ${t.requires.size_max} or fewer)` : '')).join(', '))}</div>` : ''}
    ${rules ? `<div><span class="cap">Rules</span><div class="row" style="margin-top:4px">${rules}</div></div>` : ''}${u.notes?.length ? `<ul class="note">${u.notes.map(n => `<li>${esc(typeof n === 'string' ? n : JSON.stringify(n))}</li>`).join('')}</ul>` : ''}</article>`;
  }).join('');
}

// ---------- rules
let chapter = '';
function flat(v) { if (v == null) return ''; if (Array.isArray(v)) return v.map(flat).join(', '); if (typeof v === 'object') return Object.entries(v).map(([k, x]) => `${pretty(k.replace(/_/g, '-'))}: ${flat(x)}`).join('; '); return RULE[v]?.title || String(v); }
function tableHTML(t) { const cols = t.columns, rows = t.rows || []; return `<div class="tbl"><table><tr>${cols.map(c => `<th>${esc(pretty(String(c).replace(/_/g, '-')))}</th>`).join('')}</tr>${rows.map(r => `<tr>${(Array.isArray(r) ? r : cols.map(c => r[c])).map(x => `<td>${esc(flat(x))}</td>`).join('')}</tr>`).join('')}</table></div>`; }
function ruleHTML(r) {
  let h = `<article class="rule"><h4><span>${esc(r.title)}</span><small>${r.page ? 'p. ' + esc(r.page) : ''}</small></h4><p>${esc(r.summary)}</p>`;
  const m = r.more || {};
  for (const [k, v] of Object.entries(m)) {
    if (['see_also', 'unclear', 'note', 'kind', 'replaces'].includes(k)) continue;
    const lab = k === 'points' ? '' : `<div class="cap" style="margin-top:6px">${esc(pretty(k.replace(/_/g, '-')))}</div>`;
    if (v && typeof v === 'object' && v.columns && v.rows) h += lab + tableHTML(v);
    else if (Array.isArray(v) && v.every(x => x && typeof x === 'object' && !Array.isArray(x))) { const cols = [...new Set(v.flatMap(Object.keys))]; h += lab + (cols.length <= 6 ? tableHTML({ columns: cols, rows: v }) : `<ul>${v.map(x => `<li>${esc(flat(x))}</li>`).join('')}</ul>`); }
    else if (Array.isArray(v)) h += lab + `<ul>${v.map(x => `<li>${esc(flat(x))}</li>`).join('')}</ul>`;
    else if (typeof v === 'object') h += lab + `<ul>${Object.entries(v).map(([a, b]) => `<li>${esc(pretty(a.replace(/_/g, '-')))}: ${esc(flat(b))}</li>`).join('')}</ul>`;
    else h += `<p><span class="cap">${esc(pretty(k.replace(/_/g, '-')))}</span> ${esc(v)}</p>`;
  }
  if (m.note) h += `<p class="note">${m.unclear ? 'Unclear in the book: ' : ''}${esc(m.note)}</p>`;
  const also = (m.see_also || []).filter(x => RULE[x]);
  if (also.length) h += `<div class="also">${also.map(x => `<button class="chip" data-rule="${esc(x)}">${esc(RULE[x].title)}</button>`).join('')}</div>`;
  return h + `</article>`;
}
function renderRules() {
  const q = $('#rule-q').value.trim().toLowerCase(), chs = [...new Set(RULES.map(r => r.chapter))];
  const hit = r => !q || (r.title + ' ' + r.summary + ' ' + JSON.stringify(r.more?.points || '')).toLowerCase().includes(q);
  const list = RULES.filter(r => (q || !chapter || r.chapter === chapter) && hit(r));
  $('#chapters').innerHTML = [['', 'All chapters', RULES.filter(hit).length], ...chs.map(c => [c, c, RULES.filter(r => r.chapter === c && hit(r)).length])].map(([v, l, n]) => `<button data-ch="${esc(v)}" aria-pressed="${!q && chapter === v}"><span>${esc(l)}</span><span class="num note">${n}</span></button>`).join('');
  $('#rule-count').textContent = `${list.length} rules${q ? ' matching' : chapter ? ' in ' + chapter : ''}`;
  const shown = (!q && !chapter) ? list.slice(0, 40) : list;
  $('#rulelist').innerHTML = shown.map(ruleHTML).join('') + (shown.length < list.length ? `<p class="note">Showing the first 40. Pick a chapter or search to see the rest.</p>` : '') || '<p class="note">No rule matches that search.</p>';
}
function showRule(id) { const r = RULE[id]; if (!r) return; $('#dlg-body').innerHTML = `<div class="cap">${esc(r.chapter || '')}</div>` + ruleHTML(r); const d = $('#dlg'); if (!d.open) d.showModal(); }

// ---------- learn to play: the path, the turn tracker, the worked exchange
let GUIDE = null;
const chipsFor = ids => (ids || []).filter(r => CORE[r]).map(r => `<button class="chip" data-rule="${esc(r)}">${esc(CORE[r].title)}</button>`).join('');
const turnSteps = () => GUIDE.parts.find(p => p.id === 'turn').phases.flatMap(ph => ph.steps.map(st => ({ ph, st })));
function stepHTML(st, no, ph) {
  return `<div class="step ${ph ? 'ph-' + ph.colour : ''}"><div class="no">${no}</div><div><h4>${esc(st.title)}</h4><p>${esc(st.do)}</p>${st.detail?.length ? `<ul>${st.detail.map(d => `<li>${esc(d)}</li>`).join('')}</ul>` : ''}
    ${st.first_game ? `<div class="first"><span class="cap">First game</span> ${esc(st.first_game)}</div>` : ''}<div class="chips">${chipsFor(st.rules)}${st.builder ? '<a class="chip" href="#builder" style="text-decoration:none;color:inherit">Open the builder</a>' : ''}</div></div></div>`;
}
function trackerHTML() {
  const T = (state.track ||= { turn: 1, player: 0, step: 0, over: false }), all = turnSteps(), { ph, st } = all[Math.min(T.step, all.length - 1)], inPh = all.filter(x => x.ph === ph), k = inPh.findIndex(x => x.st === st);
  if (T.over) return `<div class="tracker"><div class="big">Six turns played</div><p>Count scoring units and work out the winner, using the three steps under Ending the game.</p><div class="ctl"><button class="btn" data-trk="reset">Start a new game</button></div></div>`;
  return `<div class="tracker ph-${ph.colour}"><div class="where"><span class="big">Game turn <span class="num">${T.turn}</span> of 6</span><span class="big">${T.player ? 'Second' : 'First'} player</span><span class="cap">${esc(ph.title)}${inPh.length > 1 ? ` · step ${k + 1} of ${inPh.length}` : ''}</span></div>
    <div class="rail" role="img" aria-label="Step ${T.step + 1} of ${all.length} in this turn">${all.map((x, i) => `<i class="ph-${x.ph.colour} ${i < T.step ? 'done' : i === T.step ? 'on' : ''}"></i>`).join('')}</div>
    ${ph.blurb && k === 0 ? `<p class="note">${esc(ph.blurb)}</p>` : ''}${stepHTML(st, k + 1, ph)}
    <div class="ctl"><button class="btn" data-trk="back" ${T.step === 0 && T.turn === 1 && !T.player ? 'disabled' : ''}>Back</button><button class="btn" data-trk="next" aria-pressed="true">Next step</button><button class="btn" data-trk="phase">Skip to next phase</button><button class="btn" data-trk="turn">End this player's turn</button><button class="btn" data-trk="reset">Reset</button></div></div>`;
}
function track(act) {
  const T = state.track, all = turnSteps(), endTurn = () => { T.step = 0; if (T.player) { T.player = 0; T.turn++; if (T.turn > 6) { T.turn = 6; T.over = true; } } else T.player = 1; };
  if (act === 'reset') state.track = { turn: 1, player: 0, step: 0, over: false };
  else if (act === 'next') { if (T.step < all.length - 1) T.step++; else endTurn(); }
  else if (act === 'phase') { const i = all.findIndex((x, j) => j > T.step && x.ph !== all[T.step].ph); if (i < 0) endTurn(); else T.step = i; }
  else if (act === 'turn') endTurn();
  else if (act === 'back') { if (T.step > 0) T.step--; else if (T.player) { T.player = 0; T.step = all.length - 1; } else if (T.turn > 1) { T.turn--; T.player = 1; T.step = all.length - 1; } }
  $('#tracker').innerHTML = trackerHTML(); save();
}
function rollBeat(i) {
  const r = GUIDE.example.beats[i].roll, d = n => Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 6)), pass = (a, need) => a.filter(x => x >= need).length;
  const h = d(r.dice), hits = pass(h, r.hit), w = d(hits), wounds = pass(w, r.wound), sv = r.save == null ? [] : d(wounds), saved = r.save == null ? 0 : pass(sv, r.save);
  return `${r.dice} dice: ${hits} hit, ${wounds} wound, ${r.save == null ? 'no save allowed' : saved + ' saved'} - ${wounds - saved} ${wounds - saved === 1 ? r.saver + ' is' : r.saver + ' models are'} removed`;
}
function renderLearn() {
  if (!GUIDE) return; const G = GUIDE, ex = G.example; let no = 0;
  const parts = G.parts.map(part => `<h2 id="g-${part.id}">${esc(part.title)}</h2>${part.blurb ? `<p class="lede">${esc(part.blurb)}</p>` : ''}` +
    (part.phases ? part.phases.map(ph => `<div class="ph-${ph.colour}"><h3 id="g-${ph.id}">${esc(ph.title)}</h3>${ph.blurb ? `<p class="note" style="max-width:70ch">${esc(ph.blurb)}</p>` : ''}${ph.steps.map(st => stepHTML(st, ++no, ph)).join('')}</div>`).join('') : part.steps.map(st => stepHTML(st, ++no)).join(''))).join('');
  const exHTML = `<h2 id="g-example">${esc(ex.title)}</h2><p class="lede">${esc(ex.intro)}</p><div class="ex"><table><tr><th></th>${['WS', 'BS', 'S', 'T', 'I', 'A', 'Ld', 'Sv'].map(k => `<th>${k}</th>`).join('')}</tr>${ex.sides.map(s => `<tr><td>${s.models} &times; ${esc(s.name)}</td>${['WS', 'BS', 'S', 'T', 'I', 'A', 'Ld'].map(k => `<td class="num">${s[k]}</td>`).join('')}<td class="num">${s.Sv}+</td></tr>`).join('')}</table>
    <p class="note">${Object.values(ex.weapons).map(w => `${esc(w.name)}: range ${w.range}", Strength ${w.S}, AP ${w.AP}, ${esc(w.type)}`).join(' · ')}</p></div>` +
    ex.beats.map((b, i) => `<div class="beat"><h4>${esc(b.title)}</h4><p style="margin:4px 0 0">${esc(b.text)}</p>${b.roll ? `<div class="dice"><ol>${b.roll.why.map(w => `<li>${esc(w)}</li>`).join('')}</ol>On average about <span class="num">${b.roll.average}</span> models are removed. <button class="btn sm" data-roll="${i}">Roll it</button><div class="out" id="roll-${i}" aria-live="polite"></div></div>` : ''}
      ${b.after ? `<p class="note" style="margin:8px 0 0">${esc(b.after)}</p>` : ''}${b.army_rule ? `<p class="note" style="margin:8px 0 0"><b>Army rule: ${esc(b.army_rule.title)}.</b> ${esc(b.army_rule.summary)}</p>` : ''}<div class="chips" style="margin-top:8px;display:flex;flex-wrap:wrap;gap:5px">${chipsFor(b.rules)}</div></div>`).join('');
  $('#learn-body').innerHTML = `<p class="cap">${esc(G.guide.edition)}</p><p class="lede">${esc(G.guide.intro)}</p><h2 id="g-tracker" style="margin-top:14px">Turn tracker</h2><p class="lede">Keep this open at the table. It walks one player turn at a time and counts the six game turns.</p><div id="tracker">${trackerHTML()}</div>${parts}${exHTML}`;
  $('#learn-nav').innerHTML = [['tracker', 'Turn tracker'], ...G.parts.flatMap(p => [[p.id, p.title], ...(p.phases || []).map(ph => [ph.id, ph.title, 1])]), ['example', ex.title]].map(([id, t, sub]) => `<a href="#learn" data-go="g-${id}" class="${sub ? 'ph' : ''}">${esc(t)}</a>`).join('');
}

// ---------- library
function renderLibrary() {
  const n = LISTS.reduce((s, l) => s + l.units, 0);
  $('#tiles').innerHTML = [[LISTS.length, 'army lists extracted'], [n, 'unit entries'], [RULES.length, 'rules summarised'], [LISTS.filter(l => l.loadable).length, 'lists loadable in the builder']].map(([a, b]) => `<div class="tile"><b>${a}</b><span class="cap">${b}</span></div>`).join('');
  const fam = {}; for (const l of LISTS) (fam[l.family] ||= []).push(l);
  $('#families').innerHTML = Object.keys(fam).sort().map(f => `<div class="fam"><h3>${esc(pretty(f))}</h3><ul>${fam[f].map(l => `<li><span>${esc(l.name)} <span class="note">${esc(l.source)}</span>${l.id === state.list ? ' <span class="live">open now</span>' : l.loadable ? ` <button class="chip" data-open="${esc(l.id)}">open</button>` : ' <span class="note">variant list, not loadable yet</span>'}</span><span class="num note">${l.units} entries</span></li>`).join('')}</ul></div>`).join('');
}

// ---------- state, events, boot
function upgrade(e) {            // rosters saved before model groups: keep unit, size, rank, transport and whole-unit options
  if (Array.isArray(e.m)) return e; const u = U[e.u], f = newEntry(e.u, { k: e.k, t: e.t || '', ret: e.ret });
  if (Array.isArray(e.c)) f.m = e.c.map((n, p) => ({ n, p, o: {}, g: {} })).filter(g => g.n > 0); else if (e.p != null) f.m[0].p = e.p; else if (e.n) f.m[0].n = e.n;
  if (!f.m.length) f.m = newEntry(e.u).m;
  for (const o of u.options || []) if (!modelLevel(o, u)) { if (e.o?.[o.id] != null && !(typeof e.o[o.id] === 'object' && !Array.isArray(e.o[o.id]))) f.o[o.id] = e.o[o.id]; if (e.g?.[o.id]) f.g[o.id] = e.g[o.id]; }
  return f;
}
function save() { try { localStorage.setItem(STORE, JSON.stringify(state)); } catch (e) { } }
function route() { const v = ['builder', 'learn', 'units', 'rules', 'library'].includes(location.hash.slice(1)) ? location.hash.slice(1) : 'builder'; document.querySelectorAll('.view').forEach(s => s.hidden = s.id !== 'v-' + v); document.querySelectorAll('.tabs a').forEach(a => a.getAttribute('href') === '#' + v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')); }
function wire() {
  const find = k => state.entries.find(e => e.k === +k);
  document.addEventListener('click', ev => {
    const t = ev.target.closest('button'); if (!t) return;
    if (t.dataset.rule) return showRule(t.dataset.rule);
    if (t.dataset.trk) return track(t.dataset.trk);
    if (t.dataset.roll) { $('#roll-' + t.dataset.roll).textContent = rollBeat(+t.dataset.roll); return; }
    if (t.dataset.open) { location.hash = 'builder'; return switchList(t.dataset.open); }
    if (t.dataset.add) { addUnit(t.dataset.add); state.example = false; return renderRoster(); }
    if (t.dataset.addsub) { const [k, id] = t.dataset.addsub.split(':'); state.entries.push(newEntry(id, { par: +k })); state.example = false; return renderRoster(); }
    if (t.dataset.addret) { state.entries.push(newEntry(t.dataset.addret, { ret: true })); state.example = false; return renderRoster(); }
    if (t.dataset.split || t.dataset.delg || t.dataset.addg) {
      const [k, gi] = (t.dataset.split || t.dataset.delg || t.dataset.addg).split(':'), e = find(k); if (!e) return; const u = U[e.u];
      if (t.dataset.split) { const g = e.m[+gi]; if (g.n > 1) { g.n--; e.m.splice(+gi + 1, 0, { n: 1, p: g.p, o: {}, g: {} }); } }
      else if (t.dataset.delg) { if (e.m.length > 1) e.m.splice(+gi, 1); }
      else if (count(e) < sizeMax(u)) e.m[e.m.length - 1].n++;
      state.example = false; return renderRoster();
    }
    if (t.dataset.del) { state.entries = state.entries.filter(e => e.k !== +t.dataset.del && e.par !== +t.dataset.del); state.example = false; return renderRoster(); }
    if (t.dataset.mode) { state.mode = t.dataset.mode; state.limit = +t.dataset.limit; return renderRoster(); }
    if (t.dataset.ch != null) { chapter = t.dataset.ch; $('#rule-q').value = ''; return renderRules(); }
    if (t.id === 'clear') { state.entries = []; state.example = false; return renderRoster(); }
    if (t.id === 'example') { state.entries = exampleArmy(); state.example = true; return renderRoster(); }
    if (t.id === 'dlg-close') return $('#dlg').close();
    if (t.id === 'copy') { const txt = rosterText(); (navigator.clipboard?.writeText(txt) || Promise.reject()).then(() => t.textContent = 'Copied', () => t.textContent = 'Copy not allowed here').finally(() => setTimeout(() => t.textContent = 'Copy roster as text', 1600)); }
  });
  $('#roster').addEventListener('change', ev => {
    const t = ev.target, e = find(t.dataset.k); if (!e) return; const u = U[e.u], o = (u.options || []).find(x => x.id === t.dataset.o);
    const gi = t.dataset.gi != null ? +t.dataset.gi : null; let g = gi != null ? e.m[gi] : null;
    const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, isNaN(v) ? lo : v));
    // a limited option ("one model may...") taken by a bigger group: split off just the models allowed to have it
    const claim = () => { if (!g || !o || has(o, g)) return true; const left = limitOf(o, e) - usedBy(o, e, g); if (left <= 0) return false; if (g.n > left) { g.n -= left; const ng = { n: left, p: g.p, o: JSON.parse(JSON.stringify(g.o)), g: JSON.parse(JSON.stringify(g.g)) }; e.m.splice(gi + 1, 0, ng); g = ng; } return true; };
    const h = () => g || e;
    switch (t.dataset.t) {
      case 'n': g.n = clamp(+t.value, isVeh(u) ? sizeMin(u) : 1, Math.max(1, sizeMax(u) - (count(e) - g.n))); break;
      case 'prof': g.p = +t.value; break;
      case 'transport': e.t = t.value; break;
      case 'check': if (!t.checked) h().o[o.id] = false; else if (claim()) h().o[o.id] = true; break;
      case 'choice': if (+t.value < 0) h().o[o.id] = []; else if (claim()) h().o[o.id] = [+t.value]; break;
      case 'pick': { if (t.checked && !claim()) break; const v = new Set(h().o[o.id] || []), i = +t.dataset.i; t.checked ? v.add(i) : v.delete(i); h().o[o.id] = [...v].slice(0, o.max_choices || 99); break; }
      case 'gear': { if (t.checked && !claim()) break; const k0 = `${e.k}:${gi ?? 'u'}:${o.id}`; if (openGear.has(k0) && g && g !== e.m[gi]) openGear.add(`${e.k}:${e.m.indexOf(g)}:${o.id}`); const s2 = new Set(h().g[o.id] || []); t.checked ? s2.add(t.dataset.g) : s2.delete(t.dataset.g); h().g[o.id] = [...s2]; break; }
    }
    state.example = false; renderRoster();
  });
  $('#roster').addEventListener('toggle', ev => { const d = ev.target; if (d.dataset?.key) d.open ? openGear.add(d.dataset.key) : openGear.delete(d.dataset.key); }, true);
  $('#army-choices').addEventListener('toggle', ev => { const d = ev.target; if (d.dataset?.key) d.open ? openGear.add(d.dataset.key) : openGear.delete(d.dataset.key); }, true);
  $('#army-choices').addEventListener('change', ev => { const t = ev.target, g = (A.choices || []).find(x => x.id === t.dataset.ac); if (!g) return; const P = armyPicks(); let v = new Set(P[g.id] || []);
    if (t.checked) { if (g.max === 1) v = new Set(); v.add(t.dataset.id); } else v.delete(t.dataset.id); P[g.id] = [...v]; state.example = false; renderRoster(); });
  $('#unit-q').addEventListener('input', renderSheets);
  $('#rule-q').addEventListener('input', renderRules);
  $('#dlg').addEventListener('click', ev => { if (ev.target === $('#dlg')) $('#dlg').close(); });
  $('#learn-nav').addEventListener('click', ev => { const a = ev.target.closest('a[data-go]'); if (!a) return; ev.preventDefault(); document.getElementById(a.dataset.go)?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); });
  addEventListener('hashchange', route);
}
// Data files are scripts that call MUSTER_DATA(name, value), not JSON fetched over HTTP,
// so the app also runs when index.html is opened straight from a folder.
const DATA = {};
window.MUSTER_DATA = (name, value) => { DATA[name] = value; };
function load(name) {
  if (name in DATA) return Promise.resolve(DATA[name]);
  return new Promise((ok, fail) => { const s = document.createElement('script'); s.src = `data/${name}.js`; s.onload = () => name in DATA ? ok(DATA[name]) : fail(new Error(`data/${name}.js held no data`)); s.onerror = () => fail(new Error(`Could not load data/${name}.js`)); document.head.appendChild(s); });
}
async function loadList(id) {
  A = await load(`lists/${id}`);
  U = {}; GEAR = {}; RULE = Object.assign({}, CORE);
  for (const u of A.units) U[u.id] = u;
  for (const items of Object.values(A.armoury)) for (const it of items) if (it.id) GEAR[it.id] ||= it;
  const add = (r, chapter) => { if (r && r.id && r.title) RULE[r.id] ||= Object.assign({ chapter }, { id: r.id, title: r.title, page: r.page, summary: r.summary || '' }, { more: Object.fromEntries(Object.entries(r).filter(([k]) => !['id', 'title', 'page', 'summary'].includes(k))) }); };
  for (const r of A.army_rules) add(r, A.faction.name + ' army rules');
  for (const u of A.units) for (const r of u.unit_rules || []) add(r, u.name);
}
async function switchList(id) {
  if (!LISTS.some(l => l.id === id && l.loadable)) return;
  state.rosters[state.list] = state.entries;
  state.list = id; await loadList(id);
  state.entries = (state.rosters[id] || []).filter(e => U[e.u]).map(upgrade); state.example = false;
  $('#list-pick').value = id; renderAll();
}
function renderAll() { renderLearn(); renderCatalogue(); renderRoster(); renderSheets(); renderRules(); renderLibrary(); $('#list-source').textContent = (LISTS.find(l => l.id === state.list)?.source || '') + (A.faction.built_on ? ` · laid over ${A.faction.built_on} by the builder: check against the book` : state.list === 'space-marines' ? '' : ' · first pass in the builder: check totals against the datasheet'); }
async function start(saved) {
  [RULES, LISTS, GUIDE] = await Promise.all(['rules', 'lists', 'guide'].map(load));
  for (const r of RULES) CORE[r.id] = r;
  let s = saved && saved.entries ? saved : null;
  if (!s) try { s = JSON.parse(localStorage.getItem(STORE) || 'null'); } catch (e) { }
  if (s && Array.isArray(s.entries)) state = Object.assign(state, s, { rosters: s.rosters || {} });
  if (!LISTS.some(l => l.id === state.list && l.loadable)) state.list = 'space-marines';
  await loadList(state.list);
  if (s && Array.isArray(s.entries)) state.entries = state.entries.filter(e => U[e.u]).map(upgrade);
  else state.entries = exampleArmy();
  const fam = {}; for (const l of LISTS.filter(l => l.loadable)) (fam[l.family] ||= []).push(l);
  $('#list-pick').innerHTML = Object.keys(fam).sort().map(f => `<optgroup label="${esc(pretty(f))}">${fam[f].map(l => `<option value="${esc(l.id)}">${esc(l.name)} (${esc(l.source)})</option>`).join('')}</optgroup>`).join('');
  $('#list-pick').value = state.list; $('#list-pick').addEventListener('change', ev => switchList(ev.target.value));
  wire(); route(); renderAll();
  window.claude?.hot?.snapshot?.(() => state);
}
const boot = saved => start(saved).catch(err => { const m = document.createElement('p'); m.style.cssText = 'margin:20px;padding:12px;border:2px solid var(--crit)'; m.textContent = `The app could not start: ${err.message}. Check that the data folder sits next to index.html.`; document.querySelector('main').prepend(m); });
window.claude?.hot?.ready ? window.claude.hot.ready(boot) : boot(window.claude?.hot?.data ?? {});
