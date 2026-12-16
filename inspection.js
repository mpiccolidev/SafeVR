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
    return {section,anchor,marker};
  }).filter(Boolean);
  if (stations.length < 2) return;

  const route = document.createElement('div');
  route.className = 'inspection-route';
  route.setAttribute('aria-hidden','true');
  main.append(route);
  let start = 0, end = 1, queued = false;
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
    let current = -1;
    stations.forEach((station,i) => {if (station.y <= cursor) current = i});
    stations.forEach((station,i) => {
      station.anchor.classList.toggle('is-current',i === current);
      station.anchor.classList.toggle('is-visited',i < current);
    });
  }
  function schedule(){if(!queued){queued=true;requestAnimationFrame(update)}}
  addEventListener('scroll',schedule,{passive:true});
  addEventListener('resize',measure,{passive:true});
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(main);
  measure();
})();
