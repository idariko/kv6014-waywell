(() => {
  'use strict';
  const root = document.getElementById('waywell-calendar');
  const byId = id => document.getElementById(id);
  const storageKey = 'waywell-calendar-v1';
  const categories = {travel:'Travel & transport',stay:'Accommodation',activity:'Activities',reminder:'Personal reminders'};
  const seed = [
    {id:'flight-booking',date:'2027-01-05',title:'Flight booking',category:'travel',notes:'Confirm flight details'},
    {id:'departure',date:'2027-01-12',title:'Depart for Sri Lanka',category:'travel',notes:'Travel to Sri Lanka'},
    {id:'hotel',date:'2027-01-13',title:'Hotel check-in',category:'stay',notes:'Accommodation arrival'},
    {id:'city',date:'2027-01-16',title:'City tour',category:'activity',notes:'Explore the destination'},
    {id:'beach',date:'2027-01-20',title:'Beach day',category:'reminder',notes:'Personal plans'},
    {id:'return',date:'2027-01-26',title:'Return flight',category:'travel',notes:'Travel home'}
  ];
  let events = seed.map(event => ({...event}));
  let storageFailed = false;

  function validEvent(e) {
    return e && typeof e.id==='string' && typeof e.title==='string' && typeof e.notes==='string' && /^\d{4}-\d{2}-\d{2}$/.test(e.date) && Object.hasOwn(categories,e.category);
  }

  try {
    const saved=JSON.parse(localStorage.getItem(storageKey));

    if(Array.isArray(saved)&&saved.every(validEvent))
      events=saved;
  } catch(error) {
    storageFailed=true;
  }

  const grid = byId('cal-grid'), dialog = byId('cal-dialog'), form = byId('cal-form');
  let cursor = new Date(2027,0,1), mode='month', editing=null, returnFocus=null;
  const fmtMonth = new Intl.DateTimeFormat('en-GB',{month:'long',year:'numeric'});
  const fmtShort = new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short'});
  const fmtFull = new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'});

  function iso(d) {
    return `${String(d.getFullYear()).padStart(4,'0')}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
  }

  function parseDate(s) {
    const [y,m,d]=s.split('-').map(Number);
    return new Date(y,m-1,d);
  }

  function addDays(d,n) {
    return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
  }

  function monday(d) {
    return addDays(d,-((d.getDay()+6)%7));
  }

  function make(tag,cls,text) {
    const node=document.createElement(tag);

    if(cls)
      node.className=cls;

    if(text!==undefined)
      node.textContent=text;
    return node;
  }

  function status(message) {
    byId('cal-status').textContent=message;
  }

  function save(message) {
    try{
      localStorage.setItem(storageKey,JSON.stringify(events));
      storageFailed=false;
      status(message+' Saved in this browser.');
    } catch(error) {
      storageFailed=true;
      status(message+' Browser storage unavailable; changes may be lost on refresh.');
    }
  }

  function render() {
    const first = mode==='month'?new Date(cursor.getFullYear(),cursor.getMonth(),1):monday(cursor);
    const start = monday(first);
    const last = new Date(cursor.getFullYear(),cursor.getMonth()+1,0);
    const total = mode==='month'?Math.ceil(((first.getDay()+6)%7+last.getDate())/7)*7:7;
    const end=addDays(start,6);

    byId('cal-period').textContent=mode==='month'?fmtMonth.format(cursor):`${fmtShort.format(start)} – ${fmtShort.format(end)} ${end.getFullYear()}`;
    byId('cal-month').setAttribute('aria-pressed',String(mode==='month'));
    byId('cal-week').setAttribute('aria-pressed',String(mode==='week'));

    grid.classList.toggle('cal-week',mode==='week');grid.replaceChildren();
    ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].forEach(day=>grid.append(make('div','cal-weekday',day)));

    for(let i=0;i<total;i++){
      const day=addDays(start,i), key=iso(day);
      const cell=make('div','cal-cell'+(mode==='month'&&day.getMonth()!==cursor.getMonth()?' outside':''));
      const dayButton=make('button','cal-day',day.getDate());

      dayButton.type='button';
      dayButton.dataset.date=key;
      dayButton.setAttribute('aria-label','Add event on '+fmtFull.format(day));
      dayButton.addEventListener('click',()=>openEditor(null,key,dayButton));
      cell.append(dayButton);

      events.filter(e=>e.date===key).forEach(e=>{
        const button=make('button','cal-event cal-'+e.category,e.title);

        button.type='button';
        button.title=categories[e.category]+': '+e.title;
        button.setAttribute('aria-label','Edit '+e.title+' on '+fmtFull.format(day));
        button.addEventListener('click',()=>openEditor(e,null,button));cell.append(button);
      });

      grid.append(cell);
    }

    const upcoming=byId('cal-upcoming');
    upcoming.replaceChildren();

    const list=events.filter(e=>e.date>=iso(first)).sort((a,b)=>a.date.localeCompare(b.date)||a.title.localeCompare(b.title)).slice(0,4);

    if(!list.length)
      upcoming.append(make('p','ww-muted mb-0','No upcoming events from this period.'));

    list.forEach(e=>{
      const button=make('button','cal-upcoming');

      button.type='button';
      button.append(make('span','cal-date',fmtShort.format(parseDate(e.date)).toUpperCase()));

      const info=make('span','flex-grow-1');

      info.append(make('span','d-block small fw-semibold',e.title),make('span','d-block ww-muted',e.notes||categories[e.category]));
      button.append(info);button.addEventListener('click',()=>openEditor(e,null,button));
      upcoming.append(button);
    });
  }

  function navigate(direction) {
    const next=mode==='month'?new Date(cursor.getFullYear(),cursor.getMonth()+direction,1):addDays(cursor,7*direction);

    if(next.getFullYear()<1900||next.getFullYear()>9999)
      return;

    cursor=next;
    render();
  }

  function openEditor(event,date,trigger) {
    editing=event?event.id:null;
    returnFocus=trigger;

    form.reset();
    byId('cal-dialog-heading').textContent=event?'Edit event':'Add event';
    byId('cal-name').value=event?event.title:'';
    byId('cal-date').value=event?event.date:(date||iso(cursor));
    byId('cal-category').value=event?event.category:'travel';
    byId('cal-notes').value=event?event.notes:'';
    byId('cal-delete').hidden=!event;
    dialog.showModal();
    byId('cal-name').focus();
  }

  function closeEditor() {
    dialog.close();
  }

  byId('cal-prev').addEventListener('click',()=>navigate(-1));
  byId('cal-next').addEventListener('click',()=>navigate(1));
  byId('cal-month').addEventListener('click',()=>{mode='month';render();});
  byId('cal-week').addEventListener('click',()=>{mode='week';render();});
  byId('cal-add').addEventListener('click',()=>openEditor(null,iso(cursor),byId('cal-add')));
  byId('cal-cancel').addEventListener('click',closeEditor);

  dialog.addEventListener('close',()=>{if(returnFocus&&root.contains(returnFocus))returnFocus.focus();else byId('cal-add').focus();});
  form.addEventListener('submit',event=>{event.preventDefault();const title=byId('cal-name').value.trim();if(!title){byId('cal-name').setCustomValidity('Enter an event title.');byId('cal-name').reportValidity();return;}const date=byId('cal-date').value;const item={id:editing||('event-'+Date.now()+'-'+Math.random().toString(36).slice(2)),title,date,category:byId('cal-category').value,notes:byId('cal-notes').value.trim()};if(editing)events=events.map(e=>e.id===editing?item:e);else events.push(item);save(editing?'Event updated.':'Event added.');cursor=parseDate(date);render();closeEditor();});

  byId('cal-name').addEventListener('input',()=>byId('cal-name').setCustomValidity(''));
  byId('cal-delete').addEventListener('click',()=>{if(!editing||!window.confirm('Delete this event?'))return;events=events.filter(e=>e.id!==editing);save('Event deleted.');render();closeEditor();});

  render();if(storageFailed)status('Saved events could not be loaded. Browser storage may be unavailable.');
})();