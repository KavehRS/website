(function () {
  'use strict';

  var form = document.querySelector('form.hub-filter');
  var list = document.querySelector('[data-hub-list]');
  if (!form || !list) return;

  var input = form.querySelector('#hub-q');
  var status = document.getElementById('hub-status');
  var periodHeading = document.getElementById('notes-period-heading');
  var periodField = document.getElementById('notes-period');
  periodField = periodField && periodField.closest('.notes-period-field');

  // Readers type Arabic letters, plain digits, and either a space or nothing for a half-space
  function normalize(text) {
    return (text || '')
      .toLowerCase()
      .replace(/[يى]/g, 'ی')
      .replace(/ك/g, 'ک')
      .replace(/[ۀة]/g, 'ه')
      .replace(/[أإ]/g, 'ا')
      .replace(/[۰-۹]/g, function (d) { return String(d.charCodeAt(0) - 0x06f0); })
      .replace(/[٠-٩]/g, function (d) { return String(d.charCodeAt(0) - 0x0660); })
      .replace(/[\u064b-\u065f\u0670\u200c-\u200f\u2066-\u2069]/g, '')
      .replace(/\s+/g, ' ')
      .trim();
  }

  function toPersianDigits(value) {
    return String(value).replace(/\d/g, function (d) { return String.fromCharCode(0x06f0 + Number(d)); });
  }

  var items = Array.prototype.map.call(list.querySelectorAll(':scope > li'), function (item) {
    return { node: item, text: normalize(item.textContent) };
  });

  function apply(query) {
    var typed = (query || '').trim();
    if (input && input.value !== typed) input.value = typed;
    var words = normalize(typed).split(' ').filter(Boolean);
    var found = 0;

    items.forEach(function (item) {
      var node = item.node;
      // A search covers every period; without one the list shows the chosen period
      var visible = !node.hasAttribute('data-kind-hide') &&
        (words.length
          ? words.every(function (word) { return item.text.indexOf(word) !== -1; })
          : !node.hasAttribute('data-period-hide'));
      node.hidden = !visible;
      if (visible) found += 1;
    });

    if (periodHeading) periodHeading.hidden = words.length > 0;
    if (periodField) periodField.hidden = words.length > 0;
    if (status) {
      status.textContent = !words.length ? '' : found
        ? toPersianDigits(found) + ' نتیجه پیدا شد.'
        : 'نتیجه‌ای پیدا نشد.';
    }
  }

  window.__hubFilterApply = function () {
    apply(input ? input.value : '');
  };

  var params = new URLSearchParams(window.location.search);
  apply(params.get('q') || '');

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var q = input ? input.value.trim() : '';
    var url = new URL(window.location.href);
    if (q) url.searchParams.set('q', q);
    else url.searchParams.delete('q');
    history.replaceState(null, '', url);
    apply(q);
  });

  // The clear button of the search field
  if (input) {
    input.addEventListener('search', function () {
      if (!input.value) form.requestSubmit();
    });
  }
})();
