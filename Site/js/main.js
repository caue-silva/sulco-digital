// Sulco Digital — formulário de contato que abre o WhatsApp com a mensagem pronta.
(function () {
  var WHATSAPP = '5511986435668';

  var ano = document.getElementById('ano');
  if (ano) ano.textContent = String(new Date().getFullYear());

  // Menu do celular
  var nav = document.querySelector('.site-nav');
  var toggle = document.querySelector('.nav-toggle');
  if (nav && toggle) {
    var label = toggle.querySelector('.nav-toggle__label');
    var setOpen = function (open) {
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      label.textContent = open ? 'Fechar' : 'Menu';
    };
    toggle.addEventListener('click', function () {
      setOpen(!nav.classList.contains('is-open'));
    });
    nav.querySelectorAll('.sd-nav__links a').forEach(function (a) {
      a.addEventListener('click', function () { setOpen(false); });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); toggle.focus(); }
    });
  }

  var form = document.getElementById('contato-form');
  if (!form) return;

  var erro = document.getElementById('form-error');
  var nota = document.getElementById('form-note');
  var obrigatorios = ['nome', 'whatsapp', 'mensagem'];

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var dados = {};
    var primeiroInvalido = null;

    ['nome', 'empresa', 'whatsapp', 'mensagem'].forEach(function (nome) {
      var campo = form.elements[nome];
      var valor = campo.value.trim();
      dados[nome] = valor;
      if (obrigatorios.indexOf(nome) !== -1) {
        var invalido = valor === '';
        campo.setAttribute('aria-invalid', invalido ? 'true' : 'false');
        if (invalido && !primeiroInvalido) primeiroInvalido = campo;
      }
    });

    if (primeiroInvalido) {
      erro.hidden = false;
      primeiroInvalido.focus();
      return;
    }
    erro.hidden = true;

    var linhas = [
      'Oi, vim pelo site da Sulco Digital.',
      '',
      'Nome: ' + dados.nome,
      dados.empresa ? 'Empresa: ' + dados.empresa : null,
      'WhatsApp: ' + dados.whatsapp,
      '',
      dados.mensagem
    ].filter(function (l) { return l !== null; });

    var url = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(linhas.join('\n'));
    window.open(url, '_blank', 'noopener');
    nota.textContent = 'Quase lá. Abrimos o WhatsApp com a sua mensagem pronta: é só tocar em enviar. A gente responde em até um dia útil.';
  });
})();
