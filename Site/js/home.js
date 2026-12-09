// Sulco Digital — home: teste da busca no celular e ondas (sulcos) decorativas.
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Teste: o visitante digita o nome do negócio e vê a busca no celular
  var sel = document.getElementById('t-seg');
  var nome = document.getElementById('t-nome');
  if (sel && nome) {
    var q = document.getElementById('qtext');
    var bn = document.getElementById('bname');
    var bs = document.getElementById('bseg');
    var msg = document.getElementById('msg');
    var mt = document.getElementById('mtext');
    var timer = null, tm = null, deb = null;

    var setName = function () {
      bn.textContent = (nome.value.trim() || 'Seu negócio') + ' · Pilar do Sul';
    };

    var render = function () {
      var opt = sel.options[sel.selectedIndex];
      var full = opt.getAttribute('data-q') + ' em pilar do sul';
      setName();
      bs.textContent = opt.textContent;
      mt.textContent = opt.getAttribute('data-msg');
      msg.classList.remove('is-on');
      clearInterval(timer); clearTimeout(tm);
      if (reduce) { q.textContent = full; msg.classList.add('is-on'); return; }
      var i = 0;
      q.textContent = '';
      timer = setInterval(function () {
        i++;
        q.textContent = full.slice(0, i);
        if (i >= full.length) {
          clearInterval(timer);
          tm = setTimeout(function () { msg.classList.add('is-on'); }, 900);
        }
      }, 55);
    };

    sel.addEventListener('change', render);
    nome.addEventListener('input', function () {
      setName();
      clearTimeout(deb);
      deb = setTimeout(render, 600);
    });
    render();
  }

  // Ondas verde-limão (só em faixas escuras)
  var wave = function (W, y, amp, per) {
    var d = 'M' + (-per * 2) + ' ' + y;
    for (var x = -per * 2; x < W + per * 2; x += per) {
      d += ' c' + per / 6 + ' ' + (-amp) + ' ' + per / 3 + ' ' + (-amp) + ' ' + per / 2 + ' 0 s' + per / 3 + ' ' + amp + ' ' + per / 2 + ' 0';
    }
    return d;
  };

  if (!('ResizeObserver' in window)) return;

  document.querySelectorAll('svg[data-furrows]').forEach(function (svg) {
    var n = Number(svg.getAttribute('data-furrows')) || 5;
    var ro = new ResizeObserver(function () {
      var W = svg.clientWidth, H = svg.clientHeight;
      if (!W) return;
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      var paths = '';
      for (var k = 0; k < n; k++) paths += '<path d="' + wave(W, 40 + k * 46, 22, 160) + '"/>';
      svg.innerHTML = '<g fill="none" stroke="#b8f040" stroke-width="11" stroke-linecap="round">' + paths + '</g>';
    });
    ro.observe(svg);
  });

  var pl = document.getElementById('pline');
  if (pl) {
    new ResizeObserver(function () {
      var W = pl.clientWidth;
      if (!W) return;
      pl.setAttribute('viewBox', '0 0 ' + W + ' 64');
      pl.innerHTML = '<path d="' + wave(W, 32, 18, W / 3).replace(/^M\S+ /, 'M0 ') + '" fill="none" stroke="#2a2f36" stroke-width="6" stroke-linecap="round"/>';
    }).observe(pl);
  }
})();
