// ===== CONFIGURAÇÃO — edite aqui =====
// Número do WhatsApp comercial: 55 + DDD + número, só dígitos. Ex.: '5561999998888'
const WHATSAPP = '55DDDNUMERO';
// Demo do atendente de clínicas (Chatwoot). Enquanto o token estiver vazio, o botão abre o WhatsApp.
const CHATWOOT_URL = '';
const CHATWOOT_TOKEN = '';
// Google Ads: ID da tag (AW-...) e os rótulos das ações de conversão. Vazio = rastreamento desligado.
const GOOGLE_ADS_ID = '';
const CONVERSAO_WHATSAPP = ''; // "Contato" (clicou no WhatsApp)
const CONVERSAO_DEMO = ''; // "Testou a IAna" (mandou mensagem na demo)
// Meta (Facebook/Instagram): ID do Pixel. Vazio = desligado.
const META_PIXEL_ID = '';
// ======================================

// ===== Rastreamento de anúncios =====
(function () {
  if (GOOGLE_ADS_ID) {
    const s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GOOGLE_ADS_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GOOGLE_ADS_ID);
  }
  if (META_PIXEL_ID) {
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', META_PIXEL_ID); window.fbq('track', 'PageView');
  }
})();

// Registra uma conversão (no máximo 1 por tipo por visita, para não inflar os números).
function registrarConversao(tipo) {
  try { if (sessionStorage.getItem('conv-' + tipo)) return; sessionStorage.setItem('conv-' + tipo, '1'); } catch (e) {}
  const rotulo = tipo === 'whatsapp' ? CONVERSAO_WHATSAPP : CONVERSAO_DEMO;
  if (GOOGLE_ADS_ID && rotulo && window.gtag) {
    window.gtag('event', 'conversion', { send_to: GOOGLE_ADS_ID + '/' + rotulo, value: 1.0, currency: 'BRL' });
  }
  if (META_PIXEL_ID && window.fbq) {
    window.fbq('track', tipo === 'whatsapp' ? 'Contact' : 'Lead', { origem: document.body.dataset.pagina || 'site' });
  }
}

(function () {
  // Botões de WhatsApp: qualquer link com data-wpp="mensagem" vira um link wa.me com a mensagem pronta.
  const numeroOk = /^\d{12,13}$/.test(WHATSAPP);
  document.querySelectorAll('[data-wpp]').forEach(function (el) {
    const texto = el.getAttribute('data-wpp') || 'Olá! Vim pelo site da NoxIA.';
    if (numeroOk) {
      el.href = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(texto);
      el.target = '_blank';
      el.rel = 'noopener';
      el.addEventListener('click', function () { registrarConversao('whatsapp'); });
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
    registrarConversao('whatsapp');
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
    // Link com ?demo=1 (ex.: sitelink "Teste a IAna" do anúncio) já abre a conversa
    if (/[?&]demo=1\b/.test(location.search) && !sessionStorageGet('demo-auto')) {
      sessionStorageSet('demo-auto', '1'); window.$chatwoot.toggle('open');
    }
  });
  // "Testou a IAna" = o visitante mandou a primeira mensagem na demo (message_type 0 = enviada pelo visitante)
  window.addEventListener('chatwoot:on-message', function (e) {
    const m = e && e.detail;
    if (m && (m.message_type === 0 || m.message_type === 'incoming')) registrarConversao('demo');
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
