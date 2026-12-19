/* Professional Standard — homepage behaviour.
   Copy button, mobile menu, theme, EN/PT language, gentle reveal.
   No sound, no trackers, no network calls. Choices saved in localStorage. */
(function () {
  'use strict';

  /* ---------- i18n: English is the source text in the HTML;
     Portuguese lives here and is applied on request. ---------- */
  var PT = {
    skip: 'Pular para o conteúdo',
    navTopics: 'Temas',
    navDoors: 'Duas portas',
    navAgents: 'Para agentes',
    eyebrow: 'Um guia vivo · para pessoas e agentes de IA',
    h1: 'Parece feito por uma empresa grande. <em>Continua inconfundivelmente seu.</em>',
    lede: 'Cada regra deste guia trata de uma falha concreta e observável: um botão renderizado sobre a logo, uma página de privacidade copiada de outro produto, um site antigo competindo com o oficial na busca, um “pronto” anunciado antes de o site no ar provar. O guia diz o método, o motivo por trás dele e a evidência de que foi aplicado.',
    ctaTopics: 'Ler os nove temas',
    ctaAgent: 'Apontar um agente pra ele',
    fail1: 'Um seletor de idioma em cima da logo',
    fail2: 'Uma política de privacidade de quarenta páginas num site que não coleta nada',
    fail3: 'Código-fonte oferecido onde devia haver um instalador',
    fail4: '“Otimizado” declarado depois de checar um tamanho de tela',
    doorsTitle: 'Duas portas, mesma casa',
    doorHumanTag: 'Para pessoas',
    doorHumanTitle: 'O porquê e o como',
    doorHumanBody: 'O guia humano ensina o raciocínio por trás de cada regra, com exemplos resolvidos e os erros comuns que produzem a falha. Leia para julgar um projeto — o seu ou o de outra pessoa — contra o padrão.',
    doorHumanLink: 'Ver os temas',
    doorAgentTag: 'Para agentes de IA',
    doorAgentTitle: 'O mesmo padrão, executável',
    doorAgentBody: 'A porta do agente é o mesmo padrão escrito como regras, checklists e critérios de prova. Aponte seu agente para o arquivo de entrada e ele inventaria o projeto, carrega só os temas que se aplicam e aplica o padrão sozinho.',
    doorAgentLink: 'Copiar o prompt do agente',
    topicsTitle: 'Os nove temas',
    topicsSub: 'Carregue só os temas que se aplicam. Um app desktop não precisa de regras de sitemap; um site estático não precisa de regras de instalador.',
    t1t: 'Lançamento de site',
    t1b: 'llms.txt, robots.txt, sitemap, título e meta — a fundação invisível, verdadeira e verificada no ar.',
    t2t: 'Responsivo de verdade bonito',
    t2b: 'Composto em toda proporção, não só cabendo. Tudo dentro da área visível, conferido tamanho por tamanho.',
    t3t: 'Idioma e i18n',
    t3b: 'Inglês primeiro por padrão, menu de idioma profissional no primeiro uso, escolha salva e respeitada.',
    t4t: 'Privacidade e jurídico',
    t4b: 'Proporcional e fiel ao código. Um site que não coleta nada diz exatamente isso — sem contrato copiado.',
    t5t: 'Release desktop',
    t5b: 'Um instalador de verdade, que quem não programa abre com dois cliques. Só código-fonte é lição de casa.',
    t6t: 'Motion com função',
    t6b: 'Motion explica alguma coisa ou não se mexe — provado visualmente antes de ir ao ar, calmo com movimento reduzido.',
    t7t: 'Escrita que não soa genérica',
    t7b: 'Nomeie o padrão óbvio e escape pelos detalhes deste projeto. Se a frase cabe em qualquer produto, reescreva.',
    t8t: 'Verificação e prova',
    t8b: '“Pronto” é uma afirmação sobre o mundo. Está pronto quando o estado visível prova, não quando o deploy diz sucesso.',
    t9t: 'Higiene de projeto',
    t9b: 'Endereços antigos redirecionam em vez de competir. Nada é apagado em silêncio nem antes de o substituto estar provado.',
    agentTitle: 'Entregue ao seu agente',
    agentSub: 'Cole isto em qualquer agente de código. Ele começa pelo llms.txt, segue o arquivo de entrada do agente, inventaria antes de corrigir e prova cada correção antes de chamar de pronta.',
    copy: 'Copiar',
    agentAlt: 'Prefere ler a fonte primeiro?',
    coreTitle: 'Profissional não é estéril',
    coreBody: 'Um projeto profissional mantém a identidade — a logo, a animação, a voz — e adiciona por baixo a fundação invisível: ser encontrado, texto jurídico honesto, todo tamanho de tela respeitado, prova antes de promessa. A fundação é invisível quando funciona. É a ausência dela que as pessoas notam.',
    coreBody2: 'Este guia é vivo. Um método novo entra nele — nas duas portas — quando pode ser dito como regra, com exemplo concreto e critério de prova.',
    privacy: 'Privacidade',
    footerBy: 'Por Lucas Gabriel',
    footerLicense: 'CC-BY-4.0 — use, adapte, credite.'
  };

  var EN = {};
  document.querySelectorAll('[data-i18n]').forEach(function (el) {
    EN[el.dataset.i18n] = el.textContent;
  });
  document.querySelectorAll('[data-i18n-html]').forEach(function (el) {
    EN[el.dataset.i18nHtml] = el.innerHTML;
  });

  var TITLES = {
    en: 'Professional Standard — ship software that looks like a big company made it',
    pt: 'Professional Standard — software com cara de empresa grande, sem perder a essência'
  };

  function applyLang(lang) {
    var dict = lang === 'pt' ? PT : EN;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var v = dict[el.dataset.i18n];
      if (v) el.textContent = v;
    });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) {
      var v = dict[el.dataset.i18nHtml];
      if (v) el.innerHTML = v;
    });
    document.documentElement.lang = lang === 'pt' ? 'pt-BR' : 'en';
    document.title = TITLES[lang] || TITLES.en;
    document.querySelectorAll('[data-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.lang === lang));
    });
    try { localStorage.setItem('ps-lang', lang); } catch (e) {}
  }

  document.querySelectorAll('[data-lang]').forEach(function (b) {
    b.addEventListener('click', function () { applyLang(b.dataset.lang); });
  });

  var savedLang = null;
  try { savedLang = localStorage.getItem('ps-lang'); } catch (e) {}
  if (savedLang === 'pt') applyLang('pt');

  /* ---------- mobile menu ---------- */
  var menuBtn = document.getElementById('menuBtn');
  var nav = document.getElementById('nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        nav.classList.remove('open');
        menuBtn.setAttribute('aria-expanded', 'false');
      }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        menuBtn.setAttribute('aria-expanded', 'false');
        menuBtn.focus();
      }
    });
  }

  /* ---------- theme ---------- */
  var themeBtn = document.getElementById('themeBtn');
  function currentTheme() {
    var set = document.documentElement.dataset.theme;
    if (set) return set;
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  function syncThemeBtn() {
    if (themeBtn) themeBtn.setAttribute('aria-pressed', String(currentTheme() === 'dark'));
  }
  if (themeBtn) {
    syncThemeBtn();
    themeBtn.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      document.documentElement.dataset.theme = next;
      try { localStorage.setItem('ps-theme', next); } catch (e) {}
      syncThemeBtn();
    });
  }

  /* ---------- copy the agent prompt ---------- */
  var copyBtn = document.getElementById('copyBtn');
  var prompt = document.getElementById('agentPrompt');
  var status = document.getElementById('copyStatus');
  if (copyBtn && prompt) {
    copyBtn.addEventListener('click', function () {
      var text = prompt.textContent.trim();
      var pt = document.documentElement.lang.indexOf('pt') === 0;
      function done(ok) {
        if (status) {
          status.textContent = ok
            ? (pt ? 'Copiado. Cole no seu agente.' : 'Copied. Paste it into your agent.')
            : (pt ? 'Não consegui copiar — selecione o texto e copie manualmente.'
                  : 'Copy failed — select the text and copy it manually.');
        }
        var label = copyBtn.querySelector('[data-i18n]');
        if (label && ok) {
          var original = label.textContent;
          label.textContent = pt ? 'Copiado ✓' : 'Copied ✓';
          setTimeout(function () { label.textContent = original; }, 2200);
        }
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done(true); },
          function () { done(false); });
      } else {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (e) {}
        ta.remove();
        done(ok);
      }
    });
  }

  /* ---------- reveal on scroll (skipped entirely under reduced motion) ---------- */
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.reveal');
  if (reduced || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    items.forEach(function (el) { io.observe(el); });
  }
})();
