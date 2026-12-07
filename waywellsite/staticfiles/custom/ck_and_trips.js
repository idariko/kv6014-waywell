(() => {
  const root = document.getElementById('travel-checklist');
  const byId = id => document.getElementById(id);
  const key = 'waywell.checklist.v1';
  const initialTrip = {city:'Galle',country:'Sri Lanka',start:'2027-01-12',end:'2027-01-26',travelers:1};
  let state = {checked:{},personal:[],trip:{...initialTrip}};
  let filter = 'all';

  try {
    const saved = JSON.parse(localStorage.getItem(key));
    if (saved && typeof saved === 'object') {
      if (saved.checked && typeof saved.checked === 'object')
        state.checked = saved.checked;

      if (Array.isArray(saved.personal))
        state.personal = saved.personal.filter(item => item && typeof item.id === 'string' && typeof item.title === 'string');

      if (saved.trip && typeof saved.trip === 'object')
        state.trip = {...initialTrip,...saved.trip};
    }
  } catch (error) {
    byId('ck-storage').hidden = false;
  }

  function save() {
    try {
      localStorage.setItem(key, JSON.stringify(state));
    } catch (error) {
      byId('ck-storage').hidden = false;
    }
  }

  function renderPersonal() {
    const area = byId('ck-personal-items');
    area.replaceChildren();

    state.personal.forEach(item => {
      const row = document.createElement('div'); row.className = 'ck-item'; row.dataset.item = item.id;
      const box = document.createElement('input'); box.type = 'checkbox'; box.className = 'form-check-input'; box.id = 'ck-' + item.id;
      const label = document.createElement('label'); label.htmlFor = box.id;
      const text = document.createElement('span'); text.className = 'ck-item-title fw-medium'; text.textContent = item.title; label.append(text);
      const remove = document.createElement('button'); remove.type = 'button'; remove.className = 'btn ww-btn-light btn-sm'; remove.textContent = 'Remove'; remove.setAttribute('aria-label','Remove ' + item.title);
      remove.addEventListener('click', () => {state.personal = state.personal.filter(other => other.id !== item.id); delete state.checked[item.id]; renderPersonal(); restoreChecks(); save(); update();});
      row.append(box,label,remove); area.append(row);
    });
  }

  function restoreChecks() {
    root.querySelectorAll('[data-item]').forEach(row => {
      const box = row.querySelector('input');

      if (Object.prototype.hasOwnProperty.call(state.checked,row.dataset.item))
        box.checked = state.checked[row.dataset.item] === true;
    });
  }

  function update() {
    let total = 0, ready = 0, visible = 0;
    root.querySelectorAll('.ck-group').forEach(group => {
      let groupTotal = 0, groupDone = 0, groupVisible = 0;
      group.querySelectorAll('[data-item]').forEach(row => {
        const checked = row.querySelector('input').checked;
        groupTotal++; if (checked) groupDone++;
        row.hidden = filter === 'todo' ? checked : filter === 'done' ? !checked : false;
        if (!row.hidden) groupVisible++;
      });
      group.querySelector('[data-count]').textContent = groupDone + '/' + groupTotal;
      group.hidden = groupVisible === 0;
      total += groupTotal; ready += groupDone; visible += groupVisible;
    });

    byId('ck-all').textContent = total; byId('ck-total').textContent = total;
    byId('ck-done').textContent = ready; byId('ck-ready').textContent = ready;
    byId('ck-todo').textContent = total-ready;
    const percent = total ? 100*ready/total : 0;
    byId('ck-progress').setAttribute('aria-valuenow', Math.round(percent));
    byId('ck-progress').querySelector('.progress-bar').style.width = percent+'%';
    byId('ck-motivation').textContent = ready === total ? 'All checklist items are complete. Keep official advice up to date.' : 'One step at a time. '+(total-ready)+' small '+(total-ready===1?'step':'steps')+' left to help you feel more prepared.';
    byId('ck-empty').hidden = visible > 0;
    root.querySelectorAll('[data-filter]').forEach(btn => btn.setAttribute('aria-pressed',String(btn.dataset.filter === filter)));
  }

  root.addEventListener('change', event => {
    const row = event.target.closest('[data-item]');
    if (row && event.target.type === 'checkbox') {state.checked[row.dataset.item] = event.target.checked; save(); update();}
  });

  root.querySelectorAll('[data-filter]').forEach(btn => btn.addEventListener('click', () => { filter=btn.dataset.filter; update(); }));

  function showAdd(show) {
    byId('ck-add-form').hidden = !show;
    ['ck-add','ck-reminder'].forEach(id=>byId(id).setAttribute('aria-expanded',String(show)));

    if(show)
      byId('ck-new-title').focus();
  }

  ['ck-add','ck-reminder'].forEach(id => byId(id).addEventListener('click',()=>showAdd(true)));

  byId('ck-add-cancel').addEventListener('click',()=>{showAdd(false);byId('ck-add').focus();});

  byId('ck-add-form').addEventListener('submit',event=>{
    event.preventDefault(); const title=byId('ck-new-title').value.trim(); if(!title) return;
    state.personal.push({id:'custom-'+Date.now()+'-'+Math.random().toString(36).slice(2,8), title});

    byId('ck-new-title').value=''; filter='all'; renderPersonal(); restoreChecks(); save(); update(); showAdd(false); byId('ck-add').focus();
  });

  function dateLabel(value) {
    return new Date(value+'T00:00:00Z').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'});
  }

  function renderTrip() {
    const t=state.trip; byId('ck-city').textContent=t.city; byId('ck-country').textContent=t.country; byId('ck-destination').textContent=t.country;
    const nights=Math.round((Date.parse(t.end)-Date.parse(t.start))/86400000);

    byId('ck-dates').textContent=dateLabel(t.start)+' – '+dateLabel(t.end)+' · '+nights+' nights · '+t.travelers+' traveler'+(Number(t.travelers)===1?'':'s');
  }

  function showTrip(show) {byId('ck-trip-form').hidden=!show; byId('ck-edit').setAttribute('aria-expanded',String(show)); if(show){const t=state.trip; byId('ck-city-input').value=t.city;byId('ck-country-input').value=t.country;byId('ck-start').value=t.start;byId('ck-end').value=t.end;byId('ck-travelers').value=t.travelers;byId('ck-end').min=t.start;byId('ck-city-input').focus();}}
  byId('ck-edit').addEventListener('click',()=>showTrip(byId('ck-trip-form').hidden));

  byId('ck-trip-cancel').addEventListener('click',()=>{showTrip(false);byId('ck-edit').focus();});

  byId('ck-start').addEventListener('change',()=>{byId('ck-end').min=byId('ck-start').value;});

  byId('ck-trip-form').addEventListener('submit',event=>{event.preventDefault();const city=byId('ck-city-input').value.trim(),country=byId('ck-country-input').value.trim();if(!city||!country)return;state.trip={city,country,start:byId('ck-start').value,end:byId('ck-end').value,travelers:Number(byId('ck-travelers').value)};save();renderTrip();showTrip(false);byId('ck-edit').focus();});

  byId('ck-export').addEventListener('click',()=>{
    const lines=['Waywell – Personal travel checklist',state.trip.city+', '+state.trip.country,byId('ck-dates').textContent,''];
    root.querySelectorAll('.ck-group').forEach(group=>{const rows=group.querySelectorAll('[data-item]'); if(!rows.length)return;lines.push(group.querySelector('h2').textContent.trim());rows.forEach(row=>lines.push((row.querySelector('input').checked?'[x] ':'[ ] ')+row.querySelector('.ck-item-title').textContent));lines.push('');});

    lines.push('Task progress is not medical clearance.');const blob=new Blob([lines.join('\n')],{type:'text/plain;charset=utf-8'});const url=URL.createObjectURL(blob);const link=document.createElement('a');link.href=url;link.download='waywell-checklist.txt';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
  });

  renderPersonal(); restoreChecks(); renderTrip(); update();
})();