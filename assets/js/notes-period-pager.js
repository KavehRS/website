(function () {
  'use strict';

  var list = document.querySelector('[data-hub-list][data-notes-periods]');
  var select = document.getElementById('notes-period');
  var heading = document.getElementById('notes-period-heading');
  if (!list || !select) return;

  var SEASON_NAMES = ['بهار', 'تابستان', 'پاییز', 'زمستان'];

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
  function normalizeRequestedPeriod(requested, periodMap) {
    if (!requested) return null;
    if (periodMap[requested]) return requested;
    var monthMatch = requested.match(/^(\d{4})-(\d{2})$/);
    if (!monthMatch) return null;
    var year = Number(monthMatch[1]);
    var month = Number(monthMatch[2]);
    if (month < 1 || month > 12) return null;
    var mapped = year + '-s' + seasonIndex(month);
    return periodMap[mapped] ? mapped : null;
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

  var currentYear = toJalali(tehranNow()).year;
  var items = Array.prototype.slice.call(list.querySelectorAll(':scope > li'));
  var periodMap = {};
  var periodOrder = [];

  items.forEach(function (item) {
    var date = parseItemDate(item);
    if (!date) {
      item.removeAttribute('data-period-key');
      return;
    }
    var j = toJalali(date);
    var key = periodKey(j.year, j.month, currentYear);
    item.setAttribute('data-period-key', key);
    if (!periodMap[key]) {
      periodMap[key] = true;
      periodOrder.push(key);
    }
  });

  // Newest first: year pages (YYYY) and season pages (YYYY-sN) sort lexicographically.
  periodOrder.sort(function (a, b) {
    if (a === b) return 0;
    return a < b ? 1 : -1;
  });

  var nav = select.closest('.notes-period-nav');

  if (!periodOrder.length) {
    if (nav) nav.hidden = true;
    if (heading) heading.hidden = true;
    return;
  }

  select.innerHTML = '';
  periodOrder.forEach(function (key) {
    var option = document.createElement('option');
    option.value = key;
    option.textContent = periodLabel(key);
    select.appendChild(option);
  });
  if (nav) nav.setAttribute('data-ready', '');
  if (heading) heading.removeAttribute('hidden');

  function readRequestedPeriod() {
    var params = new URLSearchParams(window.location.search);
    var raw = params.get('period');
    var normalized = normalizeRequestedPeriod(raw, periodMap);
    if (normalized) {
      // Rewrite legacy monthly ?period=YYYY-MM links to the season key.
      if (raw && raw !== normalized) {
        var rewriteUrl = new URL(window.location.href);
        if (normalized === periodOrder[0]) rewriteUrl.searchParams.delete('period');
        else rewriteUrl.searchParams.set('period', normalized);
        history.replaceState(null, '', rewriteUrl);
      }
      return normalized;
    }
    return periodOrder[0];
  }

  function setHeading(key) {
    if (!heading) return;
    heading.textContent = periodLabel(key);
  }

  function applyPeriod(key, updateUrl) {
    if (!periodMap[key]) key = periodOrder[0];
    select.value = key;
    setHeading(key);
    items.forEach(function (item) {
      var itemKey = item.getAttribute('data-period-key');
      if (itemKey === key) item.removeAttribute('data-period-hide');
      else item.setAttribute('data-period-hide', '');
    });
    if (typeof window.__hubFilterApply === 'function') {
      window.__hubFilterApply();
    } else {
      items.forEach(function (item) {
        item.hidden = item.hasAttribute('data-period-hide');
      });
    }
    if (updateUrl) {
      var url = new URL(window.location.href);
      if (key === periodOrder[0]) url.searchParams.delete('period');
      else url.searchParams.set('period', key);
      history.replaceState(null, '', url);
    }
  }

  select.addEventListener('change', function () {
    applyPeriod(select.value, true);
  });

  window.__notesPeriodApply = function () {
    applyPeriod(select.value || readRequestedPeriod(), false);
  };

  applyPeriod(readRequestedPeriod(), false);
})();
