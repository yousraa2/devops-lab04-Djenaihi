const el = id => document.getElementById(id);
async function api(path, options={}) {
  const r = await fetch(path, options);
  const data = await r.json();
  if (!r.ok) throw Error(data.error || `HTTP ${r.status}`);
  return data;
}
async function refresh() {
  const [info,tasks] = await Promise.all([api('/api/info'),api('/api/tasks')]);
  el('info').textContent = `Version ${info.version} · Instance ${info.instance}`;
  el('count').textContent = `${tasks.filter(t=>t.done).length} / ${tasks.length} completed`;
  el('tasks').replaceChildren();
  for(const t of tasks){
    const li=document.createElement('li'); if(t.done)li.className='done';
    const label=document.createElement('span');label.textContent=t.title;
    const done=document.createElement('button');done.textContent='Complete';done.disabled=t.done;
    done.onclick=()=>action(()=>api(`/api/tasks/${t.id}`,{method:'PATCH'}));
    const del=document.createElement('button');del.className='delete';del.textContent='Delete';
    del.onclick=()=>action(()=>api(`/api/tasks/${t.id}`,{method:'DELETE'}));
    li.append(label,done,del);el('tasks').append(li);
  }
}
async function action(fn){try{el('status').textContent='';await fn();await refresh();}catch(e){el('status').textContent=e.message;}}
el('task-form').onsubmit=e=>{e.preventDefault();action(async()=>{await api('/api/tasks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title:el('title').value})});el('title').value='';});};
action(async()=>{});
