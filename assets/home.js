// The paper sheet that becomes a WhatsApp question. Runs in the page: nothing is sent.
(function(){
  // sections that moved to their own page
  var fr = document.documentElement.lang === 'fr', p = fr ? '/' : '/en/';
  var moved = fr ? {apropos:'a-propos/',soutenir:'a-propos/#soutenir',nouveautes:'a-propos/#nouveautes',langues:'a-propos/#langues',api:'api/'}
                 : {about:'about/',support:'about/#support',updates:'about/#updates',languages:'about/#languages',api:'api/'};
  var h = location.hash.slice(1); if (moved[h] && document.querySelector('.bench')) { location.replace(p + moved[h]); return; }

  var bench = document.querySelector('.bench'); if (!bench) return;
  var D = JSON.parse(document.getElementById('bench-data').textContent), L = D.l;
  var $ = function(id){ return document.getElementById(id); };
  var q = $('cq'), opt = $('copt'), optline = $('optline'), meta = $('cmeta'), out = $('cq-out'), opts = $('copts'), thread = $('thread'), hear = $('hear'), cue = $('cue');
  var chips = [].slice.call(document.querySelectorAll('.tpls button')), model = D.models[0], audio = null, touched = false;
  function type(){ var r = document.querySelector('input[name=ct]:checked'); return r ? r.value : 'yes_no'; }
  function row(a, by, st, cls){
    $('g-a').textContent = a || L.waiting; $('g-a').className = a ? '' : 'wait';
    $('g-b').textContent = by || L.dash; $('g-b').className = by ? '' : 'wait';
    $('g-s').textContent = st || L.dash; $('g-s').className = st ? cls : 'wait';
  }
  function clear(){ [].slice.call(thread.querySelectorAll('.pop')).forEach(function(e){ e.remove(); }); opts.removeAttribute('data-done'); cue.textContent = L.cue; row(); }
  function add(node){ thread.insertBefore(node, cue); }
  function bubble(text){ var d = document.createElement('div'); d.className = 'say me pop'; d.textContent = text; return d; }
  function again(){ var b = document.createElement('button'); b.type = 'button'; b.textContent = L.again; b.onclick = function(){ render(); var f = opts.querySelector('button'); if (f) f.focus(); }; cue.textContent = ''; cue.appendChild(b); }
  function answer(text, voice){
    if (opts.hasAttribute('data-done')) return; opts.setAttribute('data-done', '');
    if (voice){
      var v = bubble(''), bars = ''; [9,15,24,13,20,28,17,11,23,27,18,12,25,14,9,19,26].forEach(function(x){ bars += '<i style="height:' + x + 'px"></i>'; });
      v.innerHTML = '<span class="vbar"><span class="d"><svg width="12" height="14" viewBox="0 0 16 18" aria-hidden="true"><path d="M2 1.5v15l13-7.5z" fill="currentColor"/></svg></span><span class="w" aria-hidden="true">' + bars + '</span><span class="sr">' + L.voiceSr + '</span></span>';
      add(v); row('« ' + text + ' »', L.byVoice, L.check, 'chk');
    } else { add(bubble(text)); row(text, L.byButton, L.saved, 'ok'); }
    again();
  }
  function render(){
    clear(); if (audio){ audio.pause(); audio = null; }
    var t = type(), text = q.value.trim() || L.empty, list = [];
    out.textContent = text; optline.hidden = t !== 'choice'; opts.className = 'opts' + (t === 'rating' ? ' scale' : ''); opts.innerHTML = '';
    if (t === 'yes_no') list = L.yn; else if (t === 'rating') list = ['1','2','3','4','5'];
    else if (t === 'choice') list = opt.value.split(',').map(function(x){ return x.trim(); }).filter(Boolean).slice(0, 5);
    if (t === 'text') list = [L.speak];
    list.forEach(function(x){ var b = document.createElement('button'); b.type = 'button'; b.textContent = x;
      b.onclick = function(){ t === 'text' ? answer(L.sample, true) : answer(x); }; opts.appendChild(b); });
    var own = !model || q.value.trim() !== model.q;
    hear.hidden = own || !model.audio; meta.textContent = own ? L.own : model.meta;
    chips.forEach(function(c, i){ c.setAttribute('aria-pressed', String(!own && D.models[i] === model)); });
    if (touched) try { sessionStorage.setItem('sv_question', text === L.empty ? '' : text); } catch(e){}
  }
  chips.forEach(function(c, i){ c.addEventListener('click', function(){ touched = true; model = D.models[i]; q.value = model.q; if (model.o) opt.value = model.o; $('ct-' + model.t).checked = true; render(); }); });
  q.addEventListener('input', function(){ touched = true; render(); }); opt.addEventListener('input', render);
  document.querySelectorAll('input[name=ct]').forEach(function(r){ r.addEventListener('change', render); });
  hear.addEventListener('click', function(){
    if (audio){ audio.pause(); audio = null; return; }
    audio = new Audio(model.audio); audio.onended = function(){ audio = null; };
    var fail = function(){ audio = null; hear.hidden = true; }; audio.onerror = fail; var pr = audio.play(); if (pr) pr.catch(fail);
  });
  render();
})();
