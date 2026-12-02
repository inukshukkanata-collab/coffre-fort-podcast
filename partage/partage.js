// Partage d'un ou plusieurs épisodes (pages générées par outils/pages.py).
(function () {
  var cfg = JSON.parse(document.body.dataset.config || '{}');
  var cartes = Array.prototype.slice.call(document.querySelectorAll('.ep'));
  var cases = Array.prototype.slice.call(document.querySelectorAll('.choix input'));
  var barre = document.querySelector('.barre-partage');

  // Lien de sélection : index.html?ep=3,5 n'affiche que ces épisodes.
  var params = new URLSearchParams(location.search);
  var demandes = (params.get('ep') || '').split(',').map(function (s) { return parseInt(s, 10); })
    .filter(function (n) { return !isNaN(n); });
  if (demandes.length) {
    var vus = 0;
    cartes.forEach(function (c) {
      var garde = demandes.indexOf(+c.dataset.num) !== -1;
      c.hidden = !garde; if (garde) vus++;
    });
    var bandeau = document.querySelector('.bandeau-selection');
    if (bandeau && vus) {
      bandeau.hidden = false;
      bandeau.querySelector('p').textContent = vus === 1 ? 'Un épisode vous a été partagé.' : vus + ' épisodes vous ont été partagés.';
    }
    if (!vus) cartes.forEach(function (c) { c.hidden = false; });
  }

  // Fenêtre de partage
  var dlg = document.createElement('dialog');
  dlg.innerHTML = '<form method="dialog"><h3></h3>' +
    '<label class="sr" for="msg-partage">Message</label><textarea id="msg-partage"></textarea>' +
    '<div class="options">' +
    '<button type="button" class="btn principal large" data-act="natif">Partager…</button>' +
    '<button type="button" class="btn" data-act="copier">Copier le message</button>' +
    '<button type="button" class="btn" data-act="lien">Copier le lien</button>' +
    '<button type="button" class="btn" data-act="mail">E-mail</button>' +
    '<button type="button" class="btn" data-act="sms">Texto (SMS)</button>' +
    '<button type="button" class="btn" data-act="whatsapp">WhatsApp</button>' +
    '<button class="btn" value="fermer">Fermer</button></div><p class="statut" role="status"></p></form>';
  document.body.appendChild(dlg);
  var zone = dlg.querySelector('textarea'), statut = dlg.querySelector('.statut');
  if (!navigator.share) dlg.querySelector('[data-act="natif"]').hidden = true;
  var courant = { titre: '', lien: '' };

  function ouvrir(eps) {
    var texte, sujet, lien;
    if (eps.length === 1) {
      var e = eps[0];
      lien = e.url; sujet = cfg.emission + ' · ' + e.titre;
      texte = 'Je te recommande cet épisode du podcast ' + cfg.emission + ' :\n« ' + e.titre + ' »\n' + lien;
    } else {
      eps.sort(function (a, b) { return a.num - b.num; });
      lien = cfg.base + '/?ep=' + eps.map(function (e) { return e.num; }).join(',');
      sujet = eps.length + ' épisodes du podcast ' + cfg.emission;
      texte = 'Je te recommande ' + eps.length + ' épisodes du podcast ' + cfg.emission + ' :\n' +
        eps.map(function (e) { return '• ' + e.titre + ' : ' + e.url; }).join('\n') +
        '\n\nTous ensemble sur une seule page :\n' + lien;
    }
    courant = { titre: sujet, lien: lien };
    dlg.querySelector('h3').textContent = eps.length === 1 ? 'Partager cet épisode' : 'Partager ' + eps.length + ' épisodes';
    zone.value = texte; statut.textContent = '';
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }

  function copier(t, ok) {
    function repli() {
      var ta = document.createElement('textarea'); ta.value = t; document.body.appendChild(ta);
      ta.select(); try { document.execCommand('copy'); statut.textContent = ok; } catch (e) { statut.textContent = 'Copie impossible : sélectionnez le texte.'; }
      ta.remove();
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(t).then(function () { statut.textContent = ok; }, repli);
    else repli();
  }

  dlg.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-act]'); if (!b) return;
    var t = zone.value, enc = encodeURIComponent;
    switch (b.dataset.act) {
      case 'natif': navigator.share({ title: courant.titre, text: t }).catch(function () {}); break;
      case 'copier': copier(t, 'Message copié.'); break;
      case 'lien': copier(courant.lien, 'Lien copié.'); break;
      case 'mail': location.href = 'mailto:?subject=' + enc(courant.titre) + '&body=' + enc(t); break;
      case 'sms': location.href = 'sms:' + (/iPhone|iPad|Mac/.test(navigator.userAgent) ? '&' : '?') + 'body=' + enc(t); break;
      case 'whatsapp': window.open('https://wa.me/?text=' + enc(t), '_blank', 'noopener'); break;
    }
  });

  function infos(c) { return { num: +c.dataset.num, titre: c.dataset.titre, url: c.dataset.url }; }

  document.addEventListener('click', function (ev) {
    var b = ev.target.closest('.partager-un');
    if (b) ouvrir([infos(b.closest('.ep'))]);
    if (ev.target.closest('.partager-selection')) ouvrir(choisis().map(infos));
    if (ev.target.closest('.tout-decocher')) { cases.forEach(function (x) { x.checked = false; }); maj(); }
    if (ev.target.closest('.tout-cocher')) {
      cases.forEach(function (x) { if (!x.closest('.ep').hidden) x.checked = true; }); maj();
    }
  });

  function choisis() { return cases.filter(function (x) { return x.checked; }).map(function (x) { return x.closest('.ep'); }); }
  function maj() {
    cases.forEach(function (x) { x.closest('.ep').classList.toggle('choisi', x.checked); });
    var n = choisis().length;
    if (!barre) return;
    barre.hidden = n === 0;
    barre.querySelector('.compte').textContent = n === 1 ? '1 épisode sélectionné' : n + ' épisodes sélectionnés';
  }
  cases.forEach(function (x) { x.addEventListener('change', maj); });
  maj();
})();
