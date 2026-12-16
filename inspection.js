(() => {
  const main = document.querySelector('main');
  if (!main || !('IntersectionObserver' in window)) return;
  const ns = 'http://www.w3.org/2000/svg';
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
    const svg = document.createElementNS(ns,'svg');
    svg.classList.add('inspection-embrace');
    svg.setAttribute('aria-hidden','true');
    const path = document.createElementNS(ns,'path');
    path.classList.add('inspection-trace');
    const dot = document.createElementNS(ns,'circle');
    dot.classList.add('inspection-traveler');
    dot.setAttribute('r','5');
    svg.append(path,dot);
    section.append(svg);
    return {section,anchor,marker,svg,path,dot,progress:0,target:0,length:0,frame:0};
  }).filter(Boolean);
  if (stations.length < 2) return;

  const route = document.createElement('div');
  route.className = 'inspection-route';
  route.setAttribute('aria-hidden','true');
  main.append(route);
  let start = 0, end = 1, queued = false, current = -1, dwellTimer;
  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  const position = el => el.getBoundingClientRect().top + scrollY;
  const ease = t => t*t*(3-2*t);

  function draw(station) {
    const distance = station.progress * station.length;
    station.path.style.strokeDashoffset = String(station.length-distance);
    const point = station.path.getPointAtLength(distance);
    station.dot.setAttribute('cx',point.x);
    station.dot.setAttribute('cy',point.y);
  }
  function travel(station, destination) {
    if (station.target === destination) return;
    station.target = destination;
    cancelAnimationFrame(station.frame);
    const from = station.progress;
    if (destination) {station.section.classList.add('is-dwelling');main.classList.add('is-inspecting')}
    const startTime = performance.now();
    const duration = destination ? 2200 : 480;
    function tick(now) {
      const t = Math.min(1,(now-startTime)/duration);
      station.progress = from+(destination-from)*ease(t);
      draw(station);
      if (t<1) station.frame = requestAnimationFrame(tick);
      else if (!destination) {station.section.classList.remove('is-dwelling');main.classList.remove('is-inspecting')}
    }
    station.frame = requestAnimationFrame(tick);
  }
  function retract() {
    clearTimeout(dwellTimer);
    stations.forEach(station => {if (station.target) travel(station,0)});
  }
  function leavePath(station) {
    const {section,marker,path} = station;
    const box = section.getBoundingClientRect();
    const pin = marker.getBoundingClientRect();
    const target = section.querySelector('.split') || section.querySelector('.wrap.section') || section;
    const content = target.getBoundingClientRect();
    const pad = innerWidth <= 700 ? 8 : 14;
    const x = content.left-box.left-pad;
    const y = content.top-box.top-pad;
    const right = x+content.width+pad*2;
    const bottom = y+Math.min(content.height+pad*2,700);
    const r = 12;
    const mx = pin.left+pin.width/2-box.left;
    const my = pin.top+pin.height/2-box.top;
    const entry = Math.max(y+r,Math.min(bottom-r,my));
    path.setAttribute('d',`M ${mx} ${my} L ${x} ${entry} L ${x} ${y+r} Q ${x} ${y} ${x+r} ${y} L ${right-r} ${y} Q ${right} ${y} ${right} ${y+r} L ${right} ${bottom-r} Q ${right} ${bottom} ${right-r} ${bottom} L ${x+r} ${bottom} Q ${x} ${bottom} ${x} ${bottom-r} L ${x} ${entry}`);
    station.length = path.getTotalLength();
    path.style.strokeDasharray = String(station.length);
    draw(station);
    travel(station,1);
  }
  function armDwell() {
    if (reduced.matches || navigator.connection?.saveData || current<0 || document.hidden) return;
    const station = stations[current];
    const pin = station.marker.getBoundingClientRect();
    if (pin.bottom<90 || pin.top>innerHeight-90) return;
    dwellTimer = setTimeout(() => leavePath(station),850);
  }
  function measure() {
    const mainTop = position(main);
    const mobile = matchMedia('(max-width:700px)').matches;
    const railCenter = route.getBoundingClientRect().left+route.offsetWidth/2;
    stations.forEach(station => {
      if (mobile) station.marker.style.removeProperty('left');
      else station.marker.style.left = `${railCenter-station.anchor.getBoundingClientRect().left-station.marker.offsetWidth/2}px`;
      station.y = position(station.marker)+station.marker.offsetHeight/2;
    });
    start = stations[0].y;
    end = stations[stations.length-1].y;
    route.style.setProperty('--route-top',`${start-mainTop}px`);
    route.style.setProperty('--route-height',`${Math.max(0,end-start)}px`);
    update();
  }
  function update() {
    queued = false;
    const cursor = scrollY+Math.min(innerHeight*.42,360);
    const progress = Math.max(0,Math.min(1,(cursor-start)/(end-start || 1)));
    route.style.setProperty('--route-progress',progress.toFixed(4));
    route.style.setProperty('--route-dot-y',`${progress*Math.max(0,end-start)}px`);
    let next = -1, nearest = Infinity;
    const focus = innerHeight*.52;
    stations.forEach((station,i) => {
      const y = station.y-scrollY;
      if (y>80 && y<innerHeight-60 && Math.abs(y-focus)<nearest) {
        next=i;nearest=Math.abs(y-focus);
      }
    });
    if (next<0) stations.forEach((station,i) => {if (station.y<=cursor) next=i});
    if (next!==current) retract();
    current = next;
    stations.forEach((station,i) => {
      station.anchor.classList.toggle('is-current',i===current);
      station.anchor.classList.toggle('is-visited',i<current);
    });
    clearTimeout(dwellTimer);
    armDwell();
  }
  function schedule() {
    retract();
    if (!queued) {queued=true;requestAnimationFrame(update)}
  }
  addEventListener('scroll',schedule,{passive:true});
  addEventListener('resize',() => {retract();measure()},{passive:true});
  document.addEventListener('visibilitychange',() => {retract();if (!document.hidden) armDwell()});
  reduced.addEventListener('change',() => {retract();armDwell()});
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(main);
  measure();
})();
