---
layout: default
title: کتابخانه دیجیتال فدراسیون کوهنوردی (MSFI)
description: "فهرست فایل‌های کتابخانه دیجیتال فدراسیون کوهنوردی و صعودهای ورزشی؛ بازنشر با اجازهٔ فدراسیون روی kavehrs.com با لینک دانلود میزبان و لینک مبدأ."
permalink: /library/
lang: fa-IR
dir_attr: rtl
body_class: msfi-library-page
last_modified_at: 2026-12-09
---

{% assign lib = site.data.msfi_library %}
{% assign host = site.data.msfi_library_host.base_url | default: "https://alpinschool.github.io/msfi-library" | strip %}
{% assign host_len = host | size | minus: 1 %}
{% assign host_last = host | slice: host_len, 1 %}
{% if host_last == "/" %}
  {% assign host = host | slice: 0, host_len %}
{% endif %}

# کتابخانه دیجیتال فدراسیون کوهنوردی

<aside class="library-attribution" role="note">
  <p>فایل‌های این صفحه متعلق به <a href="https://msfi.ir/" rel="noopener">فدراسیون کوهنوردی و صعودهای ورزشی جمهوری اسلامی ایران (<span dir="ltr" lang="en">MSFI</span>)</a> هستند و با اجازهٔ فدراسیون، بنا بر اعلام مالک این سایت، اینجا فهرست و برای دانلود پایدار بازنشر شده‌اند. منبع رسمی: <a href="{{ lib.source_url }}" rel="noopener"><span dir="ltr">msfi.ir/DigitalLibrary</span></a>. هیچ مجوز آزادی برای این فایل‌ها ادعا یا اختراع نشده است.</p>
  <p>نسخهٔ میزبان فایل‌ها در مخزن <a href="{{ lib.mirror_repo }}" rel="noopener"><span dir="ltr">Alpinschool/msfi-library</span></a> نگه داشته می‌شود. پایهٔ لینک دانلود از تنظیمات سایت خوانده می‌شود: <span dir="ltr">{{ host }}</span>.</p>
</aside>

<p>در مجموع {{ lib.counts.listed_fa }} عنوان از کتابخانهٔ دیجیتال فدراسیون در این فهرست آمده است؛ {{ lib.counts.hosted_fa }} فایل روی میزبان موجود است (حدود {{ lib.counts.total_hosted_size_label }}) و {{ lib.counts.unavailable_fa }} عنوان در زمان آینه‌سازی از مبدأ در دسترس نبودند. عنوان‌ها همان نوشتار فدراسیون هستند و ترجمهٔ دوباره نشده‌اند.</p>

<p>بازگشت به <a href="{{ '/notes/' | relative_url }}">یادداشت‌ها</a>.</p>

{% for cat in lib.categories %}
## {{ cat.name }}

<table>
  <thead>
    <tr>
      <th scope="col">عنوان</th>
      <th scope="col">نوع / حجم</th>
      <th scope="col">تاریخ</th>
      <th scope="col">دانلود</th>
    </tr>
  </thead>
  <tbody>
  {% for file in cat.files %}
    <tr>
      <td>{{ file.title }}</td>
      <td>{% if file.hosted %}<span dir="ltr">{{ file.type_label }}</span>{% if file.size_label %} · {{ file.size_label }}{% endif %}{% else %}—{% endif %}</td>
      <td>{% if file.date %}{{ file.date }}{% else %}—{% endif %}</td>
      <td>
        {% if file.hosted and file.hosted_path %}
          <a href="{{ host }}/{{ file.hosted_path }}" rel="noopener">دانلود از میزبان</a>
          ·
          <a href="{{ file.original_url }}" rel="noopener">نسخهٔ مبدأ</a>
        {% else %}
          <span class="library-unavailable">در مبدأ در دسترس نیست</span>
          ·
          <a href="{{ file.original_url }}" rel="noopener">لینک مبدأ</a>
        {% endif %}
      </td>
    </tr>
  {% endfor %}
  </tbody>
</table>

{% endfor %}
