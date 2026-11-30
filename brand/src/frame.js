(function(){
  const b=document.querySelector('.board'); if(!b) return;
  const d=b.dataset, light=b.classList.contains('light');
  const logo = light ? '../../assets/symbol.png' : '../../assets/symbol.png';
  if(d.num){
    b.insertAdjacentHTML('beforeend',`
    <div class="hdr"><div class="l"><img src="${logo}"><span>Vintro Designs · Brand Identity System</span></div>
    <div class="r"><span>${d.sub||''}</span><span class="num">${d.num} / 14</span></div></div>
    <div class="ftr"><div class="ft"><small>${d.kicker||'Section'}</small>${d.title}</div>
    <div class="ta"><small>${d.arsub||'الهوية البصرية'}</small>${d.ar}</div></div>`);
  }
})();
// pseudo QR placeholder
document.querySelectorAll('[data-qr]').forEach(el=>{
  const n=21,s=+(el.dataset.qr||70),c=s/n;let seed=7;const r=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
  let h=`<svg width="${s}" height="${s}" viewBox="0 0 ${n} ${n}" shape-rendering="crispEdges"><rect width="${n}" height="${n}" fill="#fff"/>`;
  const fin=(x,y)=>`<rect x="${x}" y="${y}" width="7" height="7" fill="#0B0812"/><rect x="${x+1}" y="${y+1}" width="5" height="5" fill="#fff"/><rect x="${x+2}" y="${y+2}" width="3" height="3" fill="${el.dataset.qc||'#0B0812'}"/>`;
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){const inF=(x<8&&y<8)||(x>12&&y<8)||(x<8&&y>12);if(!inF&&r()>.52)h+=`<rect x="${x}" y="${y}" width="1" height="1" fill="#0B0812"/>`}
  h+=fin(0,0)+fin(14,0)+fin(0,14)+'</svg>';el.innerHTML=h;
});
