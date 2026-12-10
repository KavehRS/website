(function () {
  'use strict';

  var list = document.querySelector('[data-hub-list][data-notes-periods]');
  var select = document.getElementById('notes-period');
  var kindSelect = document.getElementById('notes-kind');
  var heading = document.getElementById('notes-period-heading');
  if (!list || !select) return;

  var SEASON_NAMES = ['بهار', 'تابستان', 'پاییز', 'زمستان'];
  var KIND_ALL = '';

  var DIGITS = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];

  function toPersianDigits(value) {
    return String(value).replace(/\d/g, function (digit) {
      return DIGITS[digit];
    });
  }

  // Same conversion used by _includes/jalali-date.html
  function toJalali(date) {
    var gy = date.getFullYear();
    var gm = date.getMonth() + 1;
    var gd = date.getDate();
    var gy2 = gm > 2 ? gy + 1 : gy;
    var g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334][gm - 1];
    var days =
      355666 +
      gy * 365 +
      Math.floor((gy2 + 3) / 4) -
      Math.floor((gy2 + 99) / 100) +
      Math.floor((gy2 + 399) / 400) +
      gd +
      g_d_m;
    var jy = Math.floor(days / 12053) * 33 - 1595;
    days %= 12053;
    jy += Math.floor(days / 1461) * 4;
    days %= 1461;
    if (days > 365) {
      days -= 1;
      jy += Math.floor(days / 365);
      days %= 365;
    }
    var jm;
    var jd;
    if (days < 186) {
      jm = Math.floor(days / 31) + 1;
      jd = (days % 31) + 1;
    } else {
      var daysM = days - 186;
      jm = Math.floor(daysM / 30) + 7;
      jd = (daysM % 30) + 1;
    }
    return { year: jy, month: jm, day: jd };
  }

  function tehranNow() {
    var parts = new Intl.DateTimeFormat('en-US', {
      timeZone: 'Asia/Tehran',
      year: 'numeric',
      month: 'numeric',
      day: 'numeric'
    }).formatToParts(new Date());
    var map = {};
    parts.forEach(function (part) {
      if (part.type !== 'literal') map[part.type] = Number(part.value);
    });
    return new Date(map.year, map.month - 1, map.day);
  }

  // Jalali months 1–3 بهار, 4–6 تابستان, 7–9 پاییز, 10–12 زمستان
  function seasonIndex(jm) {
    return Math.ceil(jm / 3);
  }

  function periodKey(jy, jm, currentYear) {
    if (jy < currentYear) return String(jy);
    return jy + '-s' + seasonIndex(jm);
  }

  function periodLabel(key) {
    var yearMatch = key.match(/^(\d{4})(?:-s([1-4]))?$/);
    if (!yearMatch) return key;
    var year = Number(yearMatch[1]);
    if (!yearMatch[2]) return toPersianDigits(year);
    return SEASON_NAMES[Number(yearMatch[2]) - 1] + ' ' + toPersianDigits(year);
  }

  // Old monthly links (?period=1405-09) map to the matching season page.
  function normalizeRequestedPeriod(requested, availableMap) {
    if (!requested) return null;
    if (availableMap[requested]) return requested;
    var monthMatch = requested.match(/^(\d{4})-(\d{2})$/);
    if (!monthMatch) return null;
    var year = Number(monthMatch[1]);
    var month = Number(monthMatch[2]);
    if (month < 1 || month > 12) return null;
    var mapped = year + '-s' + seasonIndex(month);
    return availableMap[mapped] ? mapped : null;
  }

  function parseItemDate(item) {
    var time = item.querySelector('time[datetime]');
    if (!time) return null;
    var raw = time.getAttribute('datetime');
    if (!raw) return null;
    var date = new Date(raw);
    if (isNaN(date.getTime())) return null;
    // Use calendar Y-M-D in Asia/Tehran so late-evening UTC posts stay on the intended day.
    var parts = new Intl.DateTimeFormat('en-US', {
      timeZone: 'Asia/Tehran',
      year: 'numeric',
      month: 'numeric',
      day: 'numeric'
    }).formatToParts(date);
    var map = {};
    parts.forEach(function (part) {
      if (part.type !== 'literal') map[part.type] = Number(part.value);
    });
    return new Date(map.year, map.month - 1, map.day);
  }

  function normalizeKind(value) {
    if (value === 'personal' || value === 'mountaineering' || value === 'american-alpine-journal') return value;
    return KIND_ALL;
  }

  var currentYear = toJalali(tehranNow()).year;
  var items = Array.prototype.slice.call(list.querySelectorAll(':scope > li'));
  var allPeriodKeys = {};

  items.forEach(function (item) {
    var date = parseItemDate(item);
    if (!date) {
      item.removeAttribute('data-period-key');
      return;
    }
    var j = toJalali(date);
    var key = periodKey(j.year, j.month, currentYear);
    item.setAttribute('data-period-key', key);
    allPeriodKeys[key] = true;
    if (!item.getAttribute('data-note-kind')) {
      item.setAttribute('data-note-kind', 'personal');
    }
  });

  function periodsForKind(kind) {
    var map = {};
    var order = [];
    items.forEach(function (item) {
      var key = item.getAttribute('data-period-key');
      if (!key) return;
      var itemKind = item.getAttribute('data-note-kind') || 'personal';
      if (kind && itemKind !== kind) return;
      if (!map[key]) {
        map[key] = true;
        order.push(key);
      }
    });
    order.sort(function (a, b) {
      if (a === b) return 0;
      return a < b ? 1 : -1;
    });
    return { map: map, order: order };
  }

  var nav = select.closest('.notes-period-nav');
  var state = {
    kind: KIND_ALL,
    period: null,
    periodMap: {},
    periodOrder: []
  };

  function syncUrl() {
    var url = new URL(window.location.href);
    if (!state.period || state.period === state.periodOrder[0]) {
      url.searchParams.delete('period');
    } else {
      url.searchParams.set('period', state.period);
    }
    if (!state.kind) url.searchParams.delete('kind');
    else url.searchParams.set('kind', state.kind);
    history.replaceState(null, '', url);
  }

  function setHeading(key) {
    if (!heading) return;
    heading.textContent = key ? periodLabel(key) : '';
  }

  function fillPeriodSelect() {
    select.innerHTML = '';
    state.periodOrder.forEach(function (key) {
      var option = document.createElement('option');
      option.value = key;
      option.textContent = periodLabel(key);
      select.appendChild(option);
    });
  }

  function applyVisibility() {
    items.forEach(function (item) {
      var itemKey = item.getAttribute('data-period-key');
      var itemKind = item.getAttribute('data-note-kind') || 'personal';
      var periodOk = itemKey === state.period;
      var kindOk = !state.kind || itemKind === state.kind;
      if (periodOk) item.removeAttribute('data-period-hide');
      else item.setAttribute('data-period-hide', '');
      if (kindOk) item.removeAttribute('data-kind-hide');
      else item.setAttribute('data-kind-hide', '');
    });
    if (typeof window.__hubFilterApply === 'function') {
      window.__hubFilterApply();
    } else {
      items.forEach(function (item) {
        item.hidden =
          item.hasAttribute('data-period-hide') || item.hasAttribute('data-kind-hide');
      });
    }
  }

  function applyFilters(opts) {
    opts = opts || {};
    var periods = periodsForKind(state.kind);
    state.periodMap = periods.map;
    state.periodOrder = periods.order;

    if (!state.periodOrder.length) {
      if (nav) nav.hidden = true;
      if (heading) heading.hidden = true;
      items.forEach(function (item) {
        item.setAttribute('data-period-hide', '');
        item.setAttribute('data-kind-hide', '');
      });
      if (typeof window.__hubFilterApply === 'function') window.__hubFilterApply();
      return;
    }

    if (nav) {
      nav.hidden = false;
      nav.setAttribute('data-ready', '');
    }
    if (heading) heading.removeAttribute('hidden');

    if (!state.periodMap[state.period]) {
      state.period = state.periodOrder[0];
    }

    fillPeriodSelect();
    select.value = state.period;
    if (kindSelect) kindSelect.value = state.kind;
    setHeading(state.period);
    applyVisibility();
    if (opts.updateUrl) syncUrl();
  }

  function readInitialState() {
    var params = new URLSearchParams(window.location.search);
    state.kind = normalizeKind(params.get('kind'));
    var periods = periodsForKind(state.kind);
    state.periodMap = periods.map;
    state.periodOrder = periods.order;
    var rawPeriod = params.get('period');
    var normalized = normalizeRequestedPeriod(rawPeriod, state.periodMap);
    state.period = normalized || state.periodOrder[0] || null;
    if (rawPeriod && normalized && rawPeriod !== normalized) {
      syncUrl();
    }
  }

  if (!Object.keys(allPeriodKeys).length) {
    if (nav) nav.hidden = true;
    if (heading) heading.hidden = true;
    return;
  }

  readInitialState();
  applyFilters({ updateUrl: false });

  select.addEventListener('change', function () {
    state.period = select.value;
    applyFilters({ updateUrl: true });
  });

  if (kindSelect) {
    kindSelect.addEventListener('change', function () {
      state.kind = normalizeKind(kindSelect.value);
      // Keep current period when possible; otherwise jump to newest for this kind.
      applyFilters({ updateUrl: true });
    });
  }

  window.__notesPeriodApply = function () {
    applyFilters({ updateUrl: false });
  };
})();
