(function () {
  var d = new Date(), m = d.getMonth() + 1, dia = d.getDate();
  if (!/[?&]nadal/.test(location.search) && !(m === 12 || (m === 1 && dia <= 6))) return;
  var logo = document.querySelector('.brandmark, header a');
  if (!logo) return;

  var css = document.createElement('style');
  css.textContent =
    '.con-gorro{position:relative}' +
    '.gorro{position:absolute;width:32px;height:27px;left:-11px;top:-7px;transform:rotate(-18deg);pointer-events:none;filter:drop-shadow(0 1px 1px rgba(0,0,0,.3))}' +
    '.nieve{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:50}' +
    '.nieve i{position:absolute;top:-10px;border-radius:50%;background:#fff;box-shadow:0 0 3px rgba(40,70,110,.55);animation:nieve linear infinite}' +
    '@keyframes nieve{to{transform:translate(var(--dx),105vh)}}' +
    '.letrero-nadal{display:inline-flex;align-items:center;gap:5px;padding:3px 10px;border:2px solid #ffd76a;border-radius:999px;background:#8e0d12;color:#ffe9a8;font:800 .82rem/1.3 "Libre Franklin",sans-serif;white-space:nowrap;animation:letrero 1.6s ease-in-out infinite}' +
    '.letrero-nadal b{font-weight:800;display:none}' +
    'html:lang(ca) .letrero-nadal b:lang(ca),html:lang(es) .letrero-nadal b:lang(es),html:lang(en) .letrero-nadal b:lang(en){display:inline}' +
    '@keyframes letrero{0%,100%{box-shadow:0 0 4px rgba(255,215,106,.4)}50%{box-shadow:0 0 14px rgba(255,215,106,.95)}}' +
    '@media (max-width:440px){.letrero-nadal{font-size:.68rem;padding:2px 6px;gap:3px}.letrero-nadal i{display:none}}' +
    '@media (prefers-reduced-motion:reduce){.letrero-nadal{animation:none}}';
  document.head.appendChild(css);

  logo.classList.add('con-gorro');
  logo.insertAdjacentHTML('beforeend',
    '<svg class="gorro" viewBox="0 0 60 50" aria-hidden="true">' +
    '<path d="M6 38 C14 16 30 4 52 10 C44 14 40 24 40 38 Z" fill="#8e0d12" stroke="#fff" stroke-width="2.5"/>' +
    '<rect x="2" y="34" width="44" height="11" rx="5.5" fill="#fff"/>' +
    '<circle cx="53" cy="11" r="6" fill="#fff"/></svg>');
  logo.insertAdjacentHTML('afterend',
    '<span class="letrero-nadal"><i aria-hidden="true">✦</i><b lang="ca">Bon Nadal</b><b lang="es">Feliz Navidad</b><b lang="en">Merry Christmas</b><i aria-hidden="true">✦</i></span>');

  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var capa = document.createElement('div');
  capa.className = 'nieve';
  capa.setAttribute('aria-hidden', 'true');
  var n = window.innerWidth < 600 ? 28 : 50;
  for (var i = 0; i < n; i++) {
    var c = document.createElement('i');
    var t = 3 + Math.random() * 5;
    c.style.left = Math.random() * 100 + '%';
    c.style.width = c.style.height = t + 'px';
    c.style.opacity = (0.5 + Math.random() * 0.5).toFixed(2);
    c.style.animationDuration = (8 + Math.random() * 10).toFixed(1) + 's';
    c.style.animationDelay = (-Math.random() * 18).toFixed(1) + 's';
    c.style.setProperty('--dx', (Math.random() * 60 - 30).toFixed(0) + 'px');
    capa.appendChild(c);
  }
  document.body.appendChild(capa);
})();
