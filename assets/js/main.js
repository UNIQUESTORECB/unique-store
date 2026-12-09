/* DICANIMAL — comportamento base do esqueleto navegável */
(function(){
  'use strict';

  // Número oficial — A CONFIRMAR com a Paula. Placeholder até lá.
  window.DICANIMAL = { whatsapp: '5500000000000' };

  // Menu mobile
  var toggle = document.querySelector('.navtoggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav){
    toggle.addEventListener('click', function(){
      nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', nav.classList.contains('open'));
    });
    nav.addEventListener('click', function(e){
      if (e.target.tagName === 'A') nav.classList.remove('open');
    });
  }

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && items.length){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){
        if (en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold:.12, rootMargin:'0px 0px -40px 0px' });
    items.forEach(function(el){ io.observe(el); });
  } else {
    items.forEach(function(el){ el.classList.add('in'); });
  }

  // Monta link de WhatsApp com mensagem pré-preenchida
  window.waLink = function(msg){
    return 'https://wa.me/' + window.DICANIMAL.whatsapp + '?text=' + encodeURIComponent(msg || 'Olá! Vim pela Dicanimal.');
  };
  document.querySelectorAll('[data-wa]').forEach(function(a){
    a.href = window.waLink(a.getAttribute('data-wa'));
    a.target = '_blank'; a.rel = 'noopener';
  });

  // Busca da Home -> leva ao Guia (esqueleto: só repassa os termos na URL)
  var sform = document.querySelector('[data-search]');
  if (sform){
    sform.addEventListener('submit', function(e){
      e.preventDefault();
      var q = (sform.querySelector('[name=q]')||{}).value || '';
      var onde = (sform.querySelector('[name=onde]')||{}).value || '';
      var params = new URLSearchParams();
      if (q) params.set('q', q);
      if (onde) params.set('onde', onde);
      window.location.href = 'guia.html' + (params.toString() ? '?' + params : '');
    });
  }

  // Ano no rodapé
  document.querySelectorAll('[data-year]').forEach(function(el){
    el.textContent = new Date().getFullYear();
  });

  // Título da página "em breve" a partir da querystring (?area=Revista)
  var soonTitle = document.querySelector('[data-soon-title]');
  if (soonTitle){
    var area = new URLSearchParams(location.search).get('area');
    if (area){
      soonTitle.textContent = area;
      document.title = area + ' — em breve · Dicanimal';
    }
  }
})();
