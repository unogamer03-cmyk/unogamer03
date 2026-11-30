// VINTRO icon set — 48px grid, 1.75 stroke, square caps, one diagonal "blade" accent (72°) per icon
const B = (d) => `<path d="${d}" stroke="url(#vg)" stroke-width="2.4" stroke-linecap="round"/>`;
const ICONS = {
  brand:   `<path d="M10 10h28v28H10z"/><path d="M17 17l7 14 7-14"/>${B('M30 8 22 40')}`,
  design:  `<path d="M12 36l4-12 16-16 8 8-16 16z"/><path d="M28 12l8 8"/><path d="M12 36l8-4"/>${B('M38 30 32 42')}`,
  ai:      `<rect x="13" y="13" width="22" height="22" rx="3"/><path d="M19 6v7M29 6v7M19 35v7M29 35v7M6 19h7M6 29h7M35 19h7M35 29h7"/>${B('M27 17 21 31')}`,
  web:     `<rect x="6" y="10" width="36" height="26" rx="3"/><path d="M6 17h36M16 42h16M24 36v6"/>${B('M28 21 23 32')}`,
  app:     `<rect x="14" y="5" width="20" height="38" rx="4"/><path d="M21 38h6"/>${B('M28 12 20 32')}`,
  ads:     `<path d="M8 20v8h6l14 9V11l-14 9z"/><path d="M34 18c3 2 3 10 0 12"/>${B('M40 12 36 24')}`,
  code:    `<path d="M16 15 7 24l9 9M32 15l9 9-9 9"/>${B('M27 10 21 38')}`,
  motion:  `<circle cx="24" cy="24" r="16"/><path d="M20 17v14l11-7z"/>${B('M38 8 34 18')}`,
  print:   `<path d="M14 18V7h20v11M14 34H8V18h32v16h-6"/><path d="M14 28h20v13H14z"/>${B('M27 30 24 39')}`,
  strategy:`<circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="9"/><circle cx="24" cy="24" r="1.5"/>${B('M40 6 25 23')}`,
  sparkle: `<path d="M24 6l4 12 12 4-12 4-4 12-4-12-12-4 12-4z"/>${B('M38 32 34 42')}`,
  layers:  `<path d="M24 7 6 16l18 9 18-9z"/><path d="M6 24l18 9 18-9M6 32l18 9 18-9"/>${B('M30 4 26 14')}`,
};
function iconSVG(name, size=48, color='currentColor'){
  return `<svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none" stroke="${color}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
  <defs><linearGradient id="vg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9AEF2"/><stop offset="1" stop-color="#8A5BCD"/></linearGradient></defs>${ICONS[name]}</svg>`;
}
document.querySelectorAll('[data-icon]').forEach(el=>{
  el.innerHTML = iconSVG(el.dataset.icon, +(el.dataset.size||48), el.dataset.color||'currentColor');
});
