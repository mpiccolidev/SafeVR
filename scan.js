(() => {
  const canvas = document.querySelector('.hero canvas');
  const ctx = canvas.getContext('2d');
  const photo = document.querySelector('.hero .hero-capture');
  const mobile = matchMedia('(max-width:700px)');
  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  if (!ctx || reduced.matches || navigator.connection?.saveData) return;

  const scan = new Image();
  const small = mobile.matches;
  scan.src = small ? 'assets/mobile-scan.webp' : 'assets/wide-scan.webp';
  const clamp = x => Math.max(0, Math.min(1,x));
  const smooth = x => clamp(x)**2 * (3-2*clamp(x));
  // Silhouettes in source pixels keep the foreground separate from the plant.
  const guide = new Path2D(small
    ? 'M115 450 L119 380 Q97 300 134 202 Q145 175 201 157 L195 110 L185 110 Q191 53 227 52 Q267 53 272 110 L261 110 L255 158 Q315 174 326 233 L342 330 L330 450 Z'
    : 'M338 360 L338 281 L354 197 Q366 158 431 143 L422 97 L412 97 Q417 40 457 39 Q497 40 502 97 L491 97 L484 143 Q546 156 561 202 L580 290 L575 360 Z');
  const background = new Path2D(guide);
  background.rect(0,0,small?360:640,small?450:360);
  const ground = small ? 211 : 194;
  const axis = small ? 115 : 207;
  // Each sweep brightens only the most recent returns.
  function sweep(mask,front,curve,drift,alpha) {
    ctx.save();
    ctx.clip(mask,'evenodd');
    ctx.translate(drift,0);
    const band = new Path2D();
    band.moveTo(-20,front+curve*axis*axis);
    const end = scan.width+20;
    band.quadraticCurveTo(axis,front-curve*axis*(end-axis),end,front+curve*(end-axis)**2);
    const area = new Path2D(band);
    area.lineTo(end,scan.height+30);
    area.lineTo(-20,scan.height+30);
    area.closePath();
    ctx.clip(area);
    ctx.globalAlpha = alpha;
    ctx.drawImage(scan,0,0);
    ctx.globalCompositeOperation = 'lighter';
    ctx.strokeStyle = '#73edff';
    ctx.globalAlpha = alpha*.48;
    ctx.lineWidth = .65;
    ctx.stroke(band);
    ctx.globalAlpha = alpha*.1;
    ctx.lineWidth = 10;
    ctx.stroke(band);
    ctx.restore();
  }
  let time = 0, previous, frame, visible = false, ready = false;
  function draw(now) {
    if (previous && now-previous < 32) {
      frame = requestAnimationFrame(draw);
      return;
    }
    time += previous ? (now-previous)/1000 : 0;
    previous = now;
    const ratio = Math.min(1.5,devicePixelRatio);
    const w = Math.round(canvas.clientWidth*ratio), h = Math.round(canvas.clientHeight*ratio);
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
    const scale = Math.max(w/scan.width,h/scan.height);
    const W = scale*scan.width, H = scale*scan.height;
    const X = (w-W)*.63, Y = small ? 0 : (h-H)*.16;
    const reveal = smooth((time-3.45)/2.05);
    ctx.clearRect(0,0,w,h);
    ctx.save();
    ctx.globalAlpha = (1-reveal)*(.99-.115*smooth(time/2));
    ctx.fillStyle = '#03141f';
    ctx.fillRect(0,0,w,h);
    ctx.translate(X,Y);
    ctx.scale(scale,scale);
    ctx.imageSmoothingEnabled = false;
    const depth = 1-smooth(time/4);
    const floor = 1-smooth(time/1.1);
    const front = ground+(scan.height-ground+24)*floor-(ground+24)*smooth((time-1)/1.18);
    sweep(background,front,.0011*floor,-3*depth,(1-reveal)*.94);
    // A closer return crosses the helmet before reaching the vest.
    ctx.save();
    const head = scan.height*(-.03+1.1*smooth((time-1.48)/1.76));
    ctx.clip(guide);
    ctx.beginPath();
    ctx.rect(0,0,scan.width,head);
    ctx.clip();
    ctx.globalAlpha = 1-reveal;
    ctx.drawImage(scan,6*depth,0);
    ctx.fillStyle = '#ffd758';
    ctx.globalAlpha = .55*(1-reveal);
    ctx.fillRect(0,head-1,scan.width,1);
    ctx.restore();
    ctx.restore();
    // A few residual returns settle and disappear.
    if (time>4) {
      ctx.fillStyle = '#9ffff2';
      ctx.globalAlpha = .55*smooth(time-4)*(1-smooth((time-5)/3));
      for(let i=1;i<95;i++){
        const x = (i*.618034%1)*w;
        const y = (.61+.38*(i*.75488%1))*h;
        const size = ratio*(1+Math.sin(i+time*3))*.8;
        ctx.fillRect(x,y,size,size);
      }
      ctx.globalAlpha = 1;
    }
    if(time<8) frame = requestAnimationFrame(draw);
    else canvas.remove();
  }
  function resume() {
    cancelAnimationFrame(frame);
    previous = undefined;
    if (reduced.matches || small !== mobile.matches) {
      time = 8;
      canvas.remove();
    }
    if (ready && visible && !document.hidden && time<8) frame = requestAnimationFrame(draw);
  }
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    resume();
  }).observe(photo);
  document.addEventListener('visibilitychange',resume);
  for (const query of [mobile,reduced]) query.addEventListener('change',resume);
  Promise.all([scan.decode(),photo.decode()]).then(() => {
    ready = true;
    resume();
  }).catch(() => canvas.remove());
})();
(() => {
  const nav = document.querySelector('header nav');
  const menu = document.createElement('button');
  menu.className = 'scan-menu';
  menu.textContent = document.documentElement.lang === 'es' ? 'Menú ☰' : 'Menu ☰';
  nav.id = 'primary-nav';
  menu.setAttribute('aria-controls',nav.id);
  const expand = value => menu.setAttribute('aria-expanded',String(value));
  expand(false);
  menu.onclick = () => expand(menu.getAttribute('aria-expanded') !== 'true');
  nav.addEventListener('click',event => {
    if (event.target.closest('a')) expand(false);
  });
  nav.parentElement.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.offsetWidth) {
      expand(false);
      menu.focus();
    }
  });
  nav.before(menu);
})();
