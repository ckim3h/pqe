// Figure sizes live in assets/data/fig-sizes.json, keyed by image file name.
//   Publications figures (data-fig-dim="h"): value = maximum height in px, default 320.
//   Lecture note figures (data-fig-dim="w"): value = width in px, default = the img's width attribute.
// The page reads that file on load, so an edit to it on GitHub shows up without a rebuild.
// Add ?size to a page's address to get a slider under each figure and a button that copies the whole file.
(function () {
  var figs = Array.prototype.slice.call(document.querySelectorAll('[data-fig]'));
  if (!figs.length) return;
  var sizes = {};
  function dim(el) { return el.dataset.figDim || 'h'; }
  function deflt(el) { return dim(el) === 'w' ? (parseInt(el.getAttribute('width'), 10) || 600) : 320; }
  function apply() {
    figs.forEach(function (el) {
      var v = sizes[el.dataset.fig] || deflt(el);
      if (dim(el) === 'w') { el.style.width = v + 'px'; } else { el.style.maxHeight = v + 'px'; }
      var lab = document.querySelector('.fs-val[data-for="' + el.dataset.fig + '"]');
      if (lab) lab.textContent = (dim(el) === 'w' ? 'width ' : 'height ') + v + 'px';
    });
  }
  fetch(document.querySelector('script[src*="fig-size.js"]').src.replace(/js\/fig-size\.js.*$/, 'data/fig-sizes.json'), { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.json() : {}; })
    .catch(function () { return {}; })
    .then(function (d) { sizes = d || {}; apply(); if (/[?&]size\b/.test(location.search)) editor(); });

  function editor() {
    figs.forEach(function (el) {
      var f = el.dataset.fig;
      var box = document.createElement('div');
      box.className = 'fs-box';
      box.innerHTML = '<span class="fs-name">' + f + '</span>' +
        '<input type="range" min="100" max="' + (dim(el) === 'w' ? 900 : 700) + '" step="10">' +
        '<span class="fs-val" data-for="' + f + '"></span>';
      var r = box.querySelector('input');
      r.value = sizes[f] || deflt(el);
      r.addEventListener('input', function () { sizes[f] = +r.value; apply(); });
      el.insertAdjacentElement('afterend', box);
    });
    var bar = document.createElement('div');
    bar.className = 'fs-bar';
    bar.innerHTML = '<b>그림 크기 조절 모드</b> <button type="button">fig-sizes.json 내용 복사</button> <span class="fs-msg"></span>';
    document.body.appendChild(bar);
    document.body.style.paddingBottom = '64px';
    bar.querySelector('button').addEventListener('click', function () {
      // Keep every entry from the file (figures on other pages too); drop entries on this page set back to default.
      var onPage = {};
      figs.forEach(function (el) { onPage[el.dataset.fig] = deflt(el); });
      var out = {};
      Object.keys(sizes).sort().forEach(function (k) {
        if (!sizes[k]) return;
        if (k in onPage && sizes[k] === onPage[k]) return;
        out[k] = sizes[k];
      });
      var text = JSON.stringify(out, null, 2) + '\n';
      var msg = bar.querySelector('.fs-msg');
      (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject())
        .then(function () { msg.textContent = '복사했습니다 (전체 ' + Object.keys(out).length + '개 그림)'; })
        .catch(function () { window.prompt('아래 내용을 복사하세요', text); });
    });
    apply();
  }
})();
