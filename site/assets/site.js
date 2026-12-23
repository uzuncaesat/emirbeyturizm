(() => {
  const $ = (s, k = document) => k.querySelector(s), kok = document.documentElement;
  // menü
  const hz = $('.hz'), hzB = $('.hz button'), ac = $('.ac');
  const hzAyar = a => { hz.classList.toggle('acik', a); hzB.setAttribute('aria-expanded', a); };
  const menu = a => { kok.classList.toggle('menulu', a); ac.setAttribute('aria-expanded', a); };
  hzB.onclick = () => hzAyar(!hz.classList.contains('acik'));
  ac.onclick = () => menu(!kok.classList.contains('menulu'));
  document.addEventListener('click', e => { if (!hz.contains(e.target)) hzAyar(false); if (!$('.ust').contains(e.target)) menu(false); });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (hz.classList.contains('acik')) { hzAyar(false); hzB.focus(); } else if (kok.classList.contains('menulu')) { menu(false); ac.focus(); }
  });
  // filo sekmeleri
  const sek = [...document.querySelectorAll('[role=tab]')];
  const secSek = t => sek.forEach(x => { const s = x === t; x.setAttribute('aria-selected', s); x.tabIndex = s ? 0 : -1; $('#' + x.getAttribute('aria-controls')).hidden = !s; });
  sek.forEach((t, i) => {
    t.onclick = () => secSek(t);
    t.onkeydown = e => { const y = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (y) { const h = sek[(i + y + sek.length) % sek.length]; secSek(h); h.focus(); } };
  });
  // teklif formu -> WhatsApp
  const form = $('.teklif');
  if (form) {
    const sec = $('#hizmet'), hata = $('#hata');
    sec.onchange = () => { hata.textContent = ''; sec.removeAttribute('aria-invalid'); };
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!sec.value) { hata.textContent = 'Lütfen bir hizmet seçin.'; sec.setAttribute('aria-invalid', 'true'); sec.focus(); return; }
      const satir = ['Merhaba, teklif almak istiyorum.', 'Hizmet: ' + sec.selectedOptions[0].text];
      for (const n of ['nereden', 'nereye', 'kisi', 'tarih']) { const g = $('#' + n); if (g.value.trim()) satir.push($(`label[for=${n}]`).textContent + ': ' + g.value.trim()); }
      window.open(form.action + '?text=' + encodeURIComponent(satir.join('\n')), '_blank', 'noopener');
    });
  }
  // kişi sayısına göre araç
  const k = $('.secici');
  if (k) {
    const kap = JSON.parse(k.dataset.kap), r = $('input', k), en = kap[kap.length - 1];
    const goster = () => {
      const n = +r.value, u = kap.find(x => n <= x[1]), a = $('p a', k);
      $('output', k).textContent = n;
      a.textContent = u ? `1 ${u[0].toLocaleLowerCase('tr')} yeterli` : `${Math.ceil(n / en[1])} ${en[0].toLocaleLowerCase('tr')} gerekir`;
      a.href = '#' + (u || en)[2];
    };
    r.oninput = goster; goster();
  }
})();
