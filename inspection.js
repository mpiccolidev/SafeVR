(() => {
  const main = document.querySelector('main');
  if (!main || !('IntersectionObserver' in window)) return;
  const ids = ['recorrido','proyecto','experiencia','control','riesgos','ordenes','drones','sensorial','evaluacion','video','galeria','tecnologia','manuales','contacto'];
  const stations = ids.map(id => {
    const section = document.getElementById(id);
    const label = section?.querySelector('.eyebrow');
    if (!label) return null;
    const anchor = label.parentElement;
    anchor.classList.add('inspection-station');
    anchor.dataset.inspection = id;
    const marker = document.createElement('span');
    marker.className = 'inspection-marker';
    marker.setAttribute('aria-hidden','true');
    label.before(marker);
    section.classList.add('inspection-frame-section');
    const frame = document.createElement('span');
    frame.className = 'inspection-embrace';
    frame.setAttribute('aria-hidden','true');
    section.append(frame);
    return {section,anchor,marker,frame};
  }).filter(Boolean);
  if (stations.length < 2) return;

  const route = document.createElement('div');
  route.className = 'inspection-route';
  route.setAttribute('aria-hidden','true');
  main.append(route);
  let start = 0, end = 1, queued = false, current = -1, dwellTimer;
  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  function clearDwell() {
    clearTimeout(dwellTimer);
    stations.forEach(station => station.section.classList.remove('is-dwelling'));
  }
  function embrace(station) {
    const {section,frame} = station;
    const box = section.getBoundingClientRect();
    const target = section.querySelector('.split') || section.querySelector('.wrap.section') || section;
    const content = target.getBoundingClientRect();
    const pad = innerWidth <= 700 ? 8 : 14;
    const height = Math.min(content.height + pad * 2, 700);
    const top = content.height + pad * 2 > height
      ? Math.min(Math.max(scrollY + 100 - (content.top + scrollY), -pad), content.height - height + pad)
      : -pad;
    frame.style.left = `${content.left - box.left - pad}px`;
    frame.style.top = `${content.top - box.top + top}px`;
    frame.style.width = `${content.width + pad * 2}px`;
    frame.style.height = `${height}px`;
    section.classList.add('is-dwelling');
  }
  function armDwell() {
    if (reduced.matches || navigator.connection?.saveData || current < 0 || document.hidden) return;
    const station = stations[current];
    const box = station.section.getBoundingClientRect();
    if (box.bottom < 100 || box.top > innerHeight - 100) return;
    dwellTimer = setTimeout(() => embrace(station), 850);
  }
  const position = el => el.getBoundingClientRect().top + scrollY;
  function measure() {
    const mainTop = position(main);
    const mobile = matchMedia('(max-width:700px)').matches;
    const railCenter = route.getBoundingClientRect().left + route.offsetWidth / 2;
    stations.forEach(station => {
      if (mobile) station.marker.style.removeProperty('left');
      else station.marker.style.left = `${railCenter - station.anchor.getBoundingClientRect().left - station.marker.offsetWidth / 2}px`;
      station.y = position(station.marker) + station.marker.offsetHeight / 2;
    });
    start = stations[0].y;
    end = stations[stations.length-1].y;
    route.style.setProperty('--route-top',`${start-mainTop}px`);
    route.style.setProperty('--route-height',`${Math.max(0,end-start)}px`);
    update();
  }
  function update() {
    queued = false;
    const cursor = scrollY + Math.min(innerHeight*.42,360);
    const progress = Math.max(0,Math.min(1,(cursor-start)/(end-start || 1)));
    route.style.setProperty('--route-progress',progress.toFixed(4));
    route.style.setProperty('--route-dot-y',`${progress * Math.max(0,end-start)}px`);
    let next = -1;
    stations.forEach((station,i) => {if (station.y <= cursor) next = i});
    if (next !== current) clearDwell();
    current = next;
    stations.forEach((station,i) => {
      station.anchor.classList.toggle('is-current',i === current);
      station.anchor.classList.toggle('is-visited',i < current);
    });
    clearTimeout(dwellTimer);
    armDwell();
  }
  function schedule(){
    clearDwell();
    if(!queued){queued=true;requestAnimationFrame(update)}
  }
  addEventListener('scroll',schedule,{passive:true});
  addEventListener('resize',() => {clearDwell();measure()},{passive:true});
  document.addEventListener('visibilitychange',() => {clearDwell();if (!document.hidden) armDwell()});
  reduced.addEventListener('change',() => {clearDwell();armDwell()});
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(main);
  measure();
})();
