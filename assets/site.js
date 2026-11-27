// ===== CONFIGURAÇÃO — edite aqui =====
// Número do WhatsApp comercial: 55 + DDD + número, só dígitos. Ex.: '5561999998888'
const WHATSAPP = '5561982718508';
// Demo do atendente de clínicas (Chatwoot). Enquanto o token estiver vazio, o botão abre o WhatsApp.
const CHATWOOT_URL = 'https://chat.venturesclinicas.com.br';
const CHATWOOT_TOKEN = 'QQQKazxj7q66dH4reVLLHBog';
// ======================================

(function () {
  // Botões de WhatsApp: qualquer link com data-wpp="mensagem" vira um link wa.me com a mensagem pronta.
  const numeroOk = /^\d{12,13}$/.test(WHATSAPP);
  document.querySelectorAll('[data-wpp]').forEach(function (el) {
    const texto = el.getAttribute('data-wpp') || 'Olá! Vim pelo site da NoxIA.';
    if (numeroOk) {
      el.href = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(texto);
      el.target = '_blank';
      el.rel = 'noopener';
    } else {
      el.addEventListener('click', function (e) {
        e.preventDefault();
        alert('Configure o número do WhatsApp em assets/site.js');
      });
    }
  });

  // Menu do celular
  const nav = document.querySelector('.nav');
  const botao = document.querySelector('.menu-botao');
  if (nav && botao) {
    botao.addEventListener('click', function () {
      const aberto = nav.classList.toggle('aberto');
      botao.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
    nav.querySelectorAll('.menu a').forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('aberto'); botao.setAttribute('aria-expanded', 'false'); });
    });
  }

  // Lua inclina levemente seguindo o mouse (computador)
  const lua = document.querySelector('.logo-anim');
  const calmo = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (lua && !calmo && window.matchMedia('(pointer: fine)').matches) {
    window.addEventListener('mousemove', function (e) {
      const x = (e.clientX / window.innerWidth - 0.5) * 2, y = (e.clientY / window.innerHeight - 0.5) * 2;
      lua.style.transform = 'perspective(800px) rotateY(' + (x * 10) + 'deg) rotateX(' + (-y * 8) + 'deg) translate(' + (x * 12) + 'px,' + (y * 10) + 'px)';
    });
  }

  // Vídeos: carregam e tocam sozinhos quando aparecem na tela. Se o celular bloquear o autoplay
  // (ex.: iPhone em Modo de Pouca Energia), troca por uma versão animada em imagem, que sempre roda.
  function trocarPorImagem(v) {
    if (!v.dataset.webp || v.dataset.trocado) return;
    v.dataset.trocado = '1';
    const img = new Image();
    img.src = v.dataset.webp; img.alt = v.getAttribute('aria-label') || ''; img.className = 'video-fallback';
    v.replaceWith(img);
  }
  function tocar(v) {
    v.muted = true; v.defaultMuted = true; v.setAttribute('muted', ''); v.playsInline = true;
    if (!v.getAttribute('src')) { v.src = v.dataset.src; v.load(); }
    const p = v.play();
    if (p && p.catch) p.catch(function () { trocarPorImagem(v); });
    setTimeout(function () { if (v.isConnected && v.paused && document.visibilityState === 'visible') trocarPorImagem(v); }, 2500);
  }
  const videos = document.querySelectorAll('video.auto');
  if ('IntersectionObserver' in window) {
    const obs = new IntersectionObserver(function (itens) {
      itens.forEach(function (it) {
        const v = it.target;
        if (it.isIntersecting) tocar(v);
        else if (v.getAttribute('src') && !v.paused) v.pause();
      });
    }, { threshold: 0.25 });
    videos.forEach(function (v) { obs.observe(v); });
  } else {
    videos.forEach(tocar);
  }


  // ===== Demo da IAna (Chatwoot) =====
  // Qualquer elemento com data-demo abre a conversa. Na página de clínicas o balão "Converse com a IAna"
  // fica sempre visível no canto e aparece um convite depois de alguns segundos.
  const naClinica = document.body.dataset.pagina === 'clinicas';
  let abrirQuandoPronto = false, carregando = false;
  function irParaWhatsApp() {
    window.open('https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent('Olá! Quero testar a IAna, a recepcionista de IA para clínicas.'), '_blank', 'noopener');
  }
  function carregarChat() {
    if (carregando || !CHATWOOT_TOKEN) return;
    carregando = true;
    window.chatwootSettings = {
      locale: 'pt_BR', position: 'right', type: 'expanded_bubble',
      launcherTitle: 'Converse com a IAna', hideMessageBubble: !naClinica
    };
    const s = document.createElement('script');
    s.src = CHATWOOT_URL + '/packs/js/sdk.js'; s.async = true; s.defer = true;
    s.onload = function () { window.chatwootSDK.run({ websiteToken: CHATWOOT_TOKEN, baseUrl: CHATWOOT_URL }); };
    s.onerror = function () { carregando = false; if (abrirQuandoPronto) { abrirQuandoPronto = false; irParaWhatsApp(); } };
    document.body.appendChild(s);
  }
  window.addEventListener('chatwoot:ready', function () {
    document.body.classList.add('chat-pronto');
    if (abrirQuandoPronto) { abrirQuandoPronto = false; window.$chatwoot.toggle('open'); }
  });
  function abrirChat() {
    esconderConvite();
    if (!CHATWOOT_TOKEN) { irParaWhatsApp(); return; }
    if (window.$chatwoot && document.body.classList.contains('chat-pronto')) { window.$chatwoot.toggle('open'); return; }
    abrirQuandoPronto = true;
    carregarChat();
    setTimeout(function () { if (abrirQuandoPronto) { abrirQuandoPronto = false; irParaWhatsApp(); } }, 8000);
  }
  document.querySelectorAll('[data-demo]').forEach(function (el) {
    el.addEventListener('click', function (e) { e.preventDefault(); abrirChat(); });
  });

  // Convite que aparece no canto da página de clínicas
  let convite = null;
  function esconderConvite() { if (convite) { convite.remove(); convite = null; } }
  if (naClinica && CHATWOOT_TOKEN) {
    setTimeout(carregarChat, 1200);
    setTimeout(function () {
      if (sessionStorageGet('convite-fechado')) return;
      convite = document.createElement('div');
      convite.className = 'ana-convite';
      convite.innerHTML = '<button type="button" class="ana-fechar" aria-label="Fechar">×</button>' +
        '<img src="/assets/logo/noxia-lua-icone.png" alt="" width="40" height="40">' +
        '<p><b>Oi! Eu sou a IAna.</b> Me pergunte qualquer coisa como se fosse um paciente da clínica.</p>';
      convite.addEventListener('click', function (e) {
        if (e.target.classList.contains('ana-fechar')) { sessionStorageSet('convite-fechado', '1'); esconderConvite(); return; }
        abrirChat();
      });
      document.body.appendChild(convite);
    }, 5000);
  }
  function sessionStorageGet(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } }
  function sessionStorageSet(k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} }

  // Ano no rodapé
  document.querySelectorAll('[data-ano]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
