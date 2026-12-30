(() => {
  const $ = (s, k = document) => k.querySelector(s), kok = document.documentElement;
  // menü
  const hzler = [...document.querySelectorAll('.hz')], ac = $('.ac');
  const hzAyar = (hz, a) => { hz.classList.toggle('acik', a); $('button', hz).setAttribute('aria-expanded', a); };
  const menu = a => { kok.classList.toggle('menulu', a); ac.setAttribute('aria-expanded', a); };
  hzler.forEach(hz => { $('button', hz).onclick = () => { const a = !hz.classList.contains('acik'); hzler.forEach(x => hzAyar(x, x === hz && a)); }; });
  ac.onclick = () => menu(!kok.classList.contains('menulu'));
  document.addEventListener('click', e => { hzler.forEach(hz => { if (!hz.contains(e.target)) hzAyar(hz, false); }); if (!$('.ust').contains(e.target)) menu(false); });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    const hz = hzler.find(x => x.classList.contains('acik'));
    if (hz) { hzAyar(hz, false); $('button', hz).focus(); } else if (kok.classList.contains('menulu')) { menu(false); ac.focus(); }
  });
  // filo sekmeleri
  const sek = [...document.querySelectorAll('[role=tab]')];
  const secSek = t => sek.forEach(x => { const s = x === t; x.setAttribute('aria-selected', s); x.tabIndex = s ? 0 : -1; $('#' + x.getAttribute('aria-controls')).hidden = !s; });
  sek.forEach((t, i) => {
    t.onclick = () => secSek(t);
    t.onkeydown = e => { const y = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (y) { const h = sek[(i + y + sek.length) % sek.length]; secSek(h); h.focus(); } };
  });
  // teklif formu -> WhatsApp
  const form = $('#teklif');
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
  // başvuru formları -> WhatsApp
  const bf = $('.basvuru');
  if (bf) {
    const alanlar = [...bf.querySelectorAll('input,select,textarea')], hataYaz = (g, m) => { $('#h-' + g.id).textContent = m; m ? g.setAttribute('aria-invalid', 'true') : g.removeAttribute('aria-invalid'); };
    const etiket = g => $(`label[for=${g.id}]`).firstChild.textContent.trim();
    const sorun = g => {
      const d = g.value.trim();
      if (g.required && !d) return g.tagName === 'SELECT' ? 'Lütfen seçim yapın.' : 'Lütfen bu alanı doldurun.';
      if (g.type === 'tel' && d.replace(/\D/g, '').length < 10) return 'Numarayı başında 0 ile eksiksiz yazın.';
      return '';
    };
    alanlar.forEach(g => g.addEventListener('input', () => hataYaz(g, '')));
    bf.addEventListener('submit', e => {
      e.preventDefault();
      alanlar.forEach(g => hataYaz(g, sorun(g)));
      const ilk = alanlar.find(sorun);
      if (ilk) { ilk.focus(); return; }
      const satir = [bf.dataset.mesaj, ...alanlar.filter(g => g.value.trim()).map(g => etiket(g) + ': ' + g.value.trim())];
      window.open(bf.action + '?text=' + encodeURIComponent(satir.join('\n')), '_blank', 'noopener');
    });
  }
  // kayan otobüs: bölüm ekrana girince bir kez oynar, hareket azaltma açıksa son haliyle durur
  const sefer = $('.sefer');
  if (sefer && window.IntersectionObserver && !matchMedia('(prefers-reduced-motion: reduce)').matches && sefer.getBoundingClientRect().bottom > 0) {
    sefer.dataset.canli = 'bekle';
    const g = new IntersectionObserver(([x]) => { if (x.isIntersecting) { sefer.dataset.canli = 'oyna'; g.disconnect(); } }, { threshold: .5 });
    g.observe(sefer);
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
