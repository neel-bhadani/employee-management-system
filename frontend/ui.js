const el = id => document.getElementById(id)
const dialog = document.querySelector('dialog')
const form = el('editor')
const base = '/api/employees'
let records = [], page = 1, direction = -1, selected, timer

function node(tag, text, cls = '') {
  const item = document.createElement(tag)
  item.textContent = text
  item.className = cls
  return item
}

function action(label, handler) {
  const button = node('button', label)
  button.onclick = handler
  return button
}

function identity(r) {
  const initials = r.full_name.split(/\s+/).slice(0,2).map(s => s[0]).join('')
  const box = node('span', '', 'identity')
  box.append(node('b', initials.toUpperCase()), node('strong', r.full_name))
  return box
}

function render() {
  const values = Object.fromEntries(['search','department','status','sort'].map(k => [k, el(k).value]))
  const rows = selectRows(records, {...values, direction})
  const count = Math.max(1, Math.ceil(rows.length / 8))
  page = Math.max(1, Math.min(page, count))
  el('rows').replaceChildren()
  for (const r of paginate(rows, page)) {
    const tr = node('tr','')
    const cell = (...items) => {
      const td = node('td','')
      td.append(...items)
      tr.append(td)
    }
    cell(identity(r), node('small',r.employee_code))
    cell(r.email, node('small',r.phone_number))
    cell(r.department, node('small',r.designation))
    cell(r.joining_date)
    cell(r.salary.toLocaleString('en-US',{style:'currency',currency:'USD'}))
    cell(node('span',r.employment_status,r.employment_status))
    cell(...['View','Edit','Delete'].map(label => action(label, () => openPanel(label,r))))
    el('rows').append(tr)
  }
  el('direction').textContent = direction === 1 ? '↑' : '↓'
  el('empty').hidden = rows.length !== 0
  el('pages').textContent = rows.length + ' employees · Page ' + page + ' of ' + count
  el('prev').disabled = page === 1
  el('next').disabled = page === count
}

async function request(path = '', method = 'GET', data) {
  const response = await fetch(base + path, {method, headers:{'Content-Type':'application/json'},
    body:JSON.stringify(data)})
  const result = await response.json()
  if (!response.ok) throw Error(result.error || 'Request failed')
  return result
}

async function refresh() {
  el('loading').hidden = false
  el('error').textContent = ''
  try {
    records = await request()
    const teams = [...new Set(records.map(r => r.department))].sort()
    const filter = el('department')
    const current = filter.value
    filter.replaceChildren(new Option('All departments',''), ...teams.map(t => new Option(t,t)))
    if (teams.includes(current)) filter.value = current
    el('teams').replaceChildren(...teams.map(t => new Option(t,t)))
    el('stats').replaceChildren(...Object.entries(statistics(records)).map(([label, value], i) => {
      const card = node('article',label)
      card.append(node('strong',value),node('i',['◎','✓','−','▦'][i]))
      return card
    }))
    el('recent').replaceChildren(...records.slice(0,3).map(r => {
      const btn = action('', () => openPanel('View',r))
      btn.append(identity(r))
      return btn
    }))
    render()
  } catch (err) {
    el('error').textContent = 'Could not load directory. Reload to retry. ' + err.message
  } finally {
    el('loading').hidden = true
  }
}

function openPanel(mode, record) {
  selected = record
  dialog.className = mode
  el('title').textContent = mode + ' employee'
  el('problem').textContent = ''
  const content = el('content')
  content.replaceChildren()
  form.hidden = el('save').hidden = mode === 'View' || mode === 'Delete'
  el('remove').hidden = mode !== 'Delete'
  form.reset()
  if (mode === 'View') {
    for (const [key,value] of Object.entries(record)) {
      content.append(node('small',key.replaceAll('_',' ')), node('div',value))
    }
  } else if (mode === 'Delete') {
    content.textContent = 'Permanently delete ' + record.full_name + ' (' + record.employee_code + ')?'
  } else if (record) {
    for (const field of form.elements) field.value = record[field.name]
  }
  dialog.showModal()
}

async function change(method, data) {
  el('remove').disabled = el('save').disabled = true
  try {
    await request(selected ? '/' + selected.id : '', method, data)
    dialog.close()
    clearTimeout(timer)
    el('toast').hidden = false
    el('toast').textContent = {POST:'Employee added',PUT:'Employee updated',DELETE:'Employee deleted'}[method]
    timer = setTimeout(() => el('toast').hidden = true, 3000)
    if (method === 'POST') clearFilters()
    await refresh()
  } catch (err) {
    el('problem').textContent = err.message
  } finally {
    el('remove').disabled = el('save').disabled = false
  }
}

function resetPage() { page = 1; render() }
function clearFilters() {
  for (const key of ['search','department','status']) el(key).value = ''
  el('sort').value = 'id'
  direction = -1
  resetPage()
}
for (const key of ['search','department','status','sort']) el(key).oninput = resetPage
el('direction').onclick = () => { direction *= -1; resetPage() }
el('clear').onclick = clearFilters
el('next').onclick = () => { page++; render() }
el('prev').onclick = () => { page--; render() }
el('add').onclick = () => openPanel('Add')
el('cancel').onclick = el('close').onclick = () => dialog.close()
el('remove').onclick = () => change('DELETE')
form.onsubmit = event => {
  event.preventDefault()
  change(selected ? 'PUT' : 'POST', Object.fromEntries(new FormData(form)))
}
refresh()
