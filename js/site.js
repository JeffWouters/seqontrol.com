/* SeQontrol site chrome. No dependencies, no network calls.
   Three jobs: the mobile nav, the current-page nav marker, and the footer year. */
(function () {
  'use strict';

  // --- mobile nav -----------------------------------------------------------
  var toggle = document.querySelector('.nav-toggle');
  var links = document.getElementById('nav-links');

  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });

    // Close on navigation. Most menu entries load a new document, which closes the panel for free —
    // but four do not. build_nav.py emits the unreleased products as coming.html#dredd and friends,
    // so on products/coming.html itself those are same-document jumps: nothing unloads, the target
    // scrolls to just under the header, and the still-open opaque panel covers it. Half the product
    // menu read as dead links on the one page that describes those products.
    links.addEventListener('click', function (e) {
      // Only close when the click is actually going to navigate this document. A middle-click or a
      // Ctrl/Cmd/Shift/Alt-click opens a new tab and leaves this page exactly where it was, so
      // closing the panel would make the menu vanish with nothing having visibly happened - and at
      // this breakpoint the open class is the only thing rendering it.
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.defaultPrevented) return;
      var el = e.target;
      while (el && el !== links && el.tagName !== 'A') el = el.parentNode;
      if (!el || el.tagName !== 'A') return;
      links.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    });

    // Close on Escape so keyboard users are not trapped behind the panel.
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && links.classList.contains('open')) {
        links.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  // --- current page ---------------------------------------------------------
  // Marks the nav entry for the page you are on, by comparing whole resolved
  // paths. The previous version compared only the last path segment, which is
  // how the home page came to light up Guides: "/" resolves to index.html, and
  // the Guides link is guides/index.html, whose last segment is index.html too.
  // Products escaped that only because of a string test for "products/" - and
  // the same shortcut meant /guides/ never marked itself, since there the last
  // segment is "guides" and no nav href ends in it.
  //
  // a.pathname is the href already resolved against this page, so a link one
  // directory down is compared the way the browser would follow it.

  // One spelling per page: a directory index is the directory, a directory
  // carries its trailing slash, and a page keeps its .html.
  function canon(p) {
    p = p.replace(/\/index\.html$/, '/');
    var last = p.substring(p.lastIndexOf('/') + 1);
    if (last && last.indexOf('.') === -1) p += '/';
    return p || '/';
  }

  var here = canon(window.location.pathname);

  Array.prototype.forEach.call(document.querySelectorAll('.nav-links a'), function (a) {
    if (a.classList.contains('btn')) return;
    var target = canon(a.pathname);
    // A section index owns the pages beneath it, so a product page marks
    // Products and a guide marks Guides. Excluding '/' stops a home link, if
    // one is ever added, from owning the whole site.
    var owns = target !== '/' && target.charAt(target.length - 1) === '/' &&
               here.indexOf(target) === 0;

    if (here === target || owns) {
      a.setAttribute('aria-current', 'page');
    }
  });

  // --- footer year ----------------------------------------------------------
  Array.prototype.forEach.call(document.querySelectorAll('[data-year]'), function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  // --- audience doors (home page) -------------------------------------------
  // Progressive, like the tabs below. The markup ships two plain links (#estate, #fleet) and both
  // audience sections visible, so without JavaScript each door is an in-page jump and nothing is
  // hidden. Here they become a switch: the chosen door is marked aria-current and every element
  // carrying the other door's data-door-panel is hidden - the section under the hero and the
  // closing call-to-action alike. [data-doors-ready] goes on <html> because the panels are not
  // inside the doors' container, and print CSS keys off it to show both on paper.
  var doorRoot = document.querySelector('[data-doors]');
  if (doorRoot) {
    var doors = [].slice.call(doorRoot.querySelectorAll('[data-door]'));
    var doorPanels = [].slice.call(document.querySelectorAll('[data-door-panel]'));
    var pickDoor = function (name) {
      doors.forEach(function (d) {
        d.setAttribute('aria-current', d.getAttribute('data-door') === name ? 'true' : 'false');
      });
      doorPanels.forEach(function (p) { p.hidden = p.getAttribute('data-door-panel') !== name; });
    };
    doors.forEach(function (d) {
      d.addEventListener('click', function (e) {
        // A modified click opens a new tab; leave that to the browser.
        if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        var name = d.getAttribute('data-door');
        pickDoor(name);
        // Keep the choice in the address so a shared link opens the same door. replaceState, not a
        // hash assignment, because assigning the hash would jump the page to the section.
        if (window.history && history.replaceState) history.replaceState(null, '', '#' + name);
      });
    });
    document.documentElement.setAttribute('data-doors-ready', '');
    var wantDoor = window.location.hash.replace('#', '');
    pickDoor(doors.some(function (d) { return d.getAttribute('data-door') === wantDoor; })
      ? wantDoor : doors[0].getAttribute('data-door'));
  }

  // --- product carousel (home page) -------------------------------------------
  // Progressive, like the tabs below: the markup ships every slide visible and the controls hidden.
  // Here the slides become one-at-a-time. Inactive slides are hidden with visibility rather than
  // [hidden] so they keep their place in the shared grid cell and the box never changes height.
  //
  // Automatic rotation, with the limits that make it acceptable (WCAG 2.2.2 among them):
  //  - one slide every INTERVAL ms, only while the carousel is on screen and the tab is visible;
  //  - one round only: it stops when it is back on the first slide;
  //  - a visible pause/play button, and a progress line so the change is never a surprise;
  //  - any click, touch, hover or keyboard focus inside the carousel stops it for good, unless the
  //    visitor pressed play themselves, in which case only the controls stop it;
  //  - never starts on its own for visitors who ask their system for reduced motion.
  Array.prototype.forEach.call(document.querySelectorAll('[data-carousel]'), function (root) {
    var tabs = [].slice.call(root.querySelectorAll('[role="tab"]'));
    var slides = [].slice.call(root.querySelectorAll('[role="tabpanel"]'));
    var count = root.querySelector('.carousel-count');
    var playBtn = root.querySelector('[data-carousel-play]');
    var progress = root.querySelector('.carousel-progress');
    var slideBox = root.querySelector('.carousel-slides');
    if (!tabs.length || tabs.length !== slides.length) return;

    var INTERVAL = 10000;
    var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var current = 0;
    var playing = !reduced;     // rotation wanted
    var chosen = false;         // the visitor pressed play themselves
    var inView = false;
    var timer = null;
    var advanced = 0;           // slides moved by the timer in this round

    if (progress) progress.style.setProperty('--carousel-interval', INTERVAL + 'ms');

    function show(index, moveFocus) {
      current = (index + slides.length) % slides.length;
      tabs.forEach(function (tab, i) {
        var on = i === current;
        tab.setAttribute('aria-selected', String(on));
        tab.setAttribute('tabindex', on ? '0' : '-1');
        if (on) { slides[i].removeAttribute('data-inactive'); slides[i].removeAttribute('aria-hidden'); }
        else { slides[i].setAttribute('data-inactive', ''); slides[i].setAttribute('aria-hidden', 'true'); }
        // Keep focusable content in hidden slides out of the tab order.
        [].forEach.call(slides[i].querySelectorAll('a, [tabindex]'), function (el) {
          if (on) {
            if (el.hasAttribute('data-carousel-tabindex')) {
              el.setAttribute('tabindex', el.getAttribute('data-carousel-tabindex'));
              el.removeAttribute('data-carousel-tabindex');
            } else if (el.getAttribute('tabindex') === '-1' && el.tagName === 'A') {
              el.removeAttribute('tabindex');
            }
          } else {
            if (el.hasAttribute('tabindex') && !el.hasAttribute('data-carousel-tabindex')) {
              el.setAttribute('data-carousel-tabindex', el.getAttribute('tabindex'));
            }
            el.setAttribute('tabindex', '-1');
          }
        });
      });
      if (count) count.textContent = (current + 1) + ' / ' + slides.length;
      if (moveFocus) tabs[current].focus();
    }

    function running() { return playing && inView && !document.hidden; }

    // (Re)start the clock for the slide on screen, or stop it. Called after every state change.
    function schedule() {
      clearTimeout(timer);
      timer = null;
      if (progress) {
        progress.removeAttribute('data-run');
        void progress.offsetWidth;   // restart the fill from empty
      }
      if (playBtn) {
        if (playing) playBtn.removeAttribute('data-paused'); else playBtn.setAttribute('data-paused', '');
        playBtn.setAttribute('aria-label', playing ? 'Pause automatic rotation' : 'Start automatic rotation');
      }
      // Screen readers: announce slide changes only when a person caused them.
      if (slideBox) slideBox.setAttribute('aria-live', playing ? 'off' : 'polite');
      if (!running()) return;
      if (progress) progress.setAttribute('data-run', '');
      timer = setTimeout(function () {
        show(current + 1);
        advanced += 1;
        if (current === 0 && advanced >= slides.length) playing = false;   // one round, then rest
        schedule();
      }, INTERVAL);
    }

    function stop() {
      if (!playing && !timer) return;
      playing = false;
      schedule();
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { show(i); stop(); });
      tab.addEventListener('keydown', function (e) {
        var next = null;
        if (e.key === 'ArrowRight') next = i + 1;
        else if (e.key === 'ArrowLeft') next = i - 1;
        else if (e.key === 'Home') next = 0;
        else if (e.key === 'End') next = tabs.length - 1;
        if (next === null) return;
        e.preventDefault();
        show(next, true);
        stop();
      });
    });
    [].forEach.call(root.querySelectorAll('[data-carousel-step]'), function (btn) {
      btn.addEventListener('click', function () {
        show(current + parseInt(btn.getAttribute('data-carousel-step'), 10));
        stop();
      });
    });
    if (playBtn) {
      playBtn.addEventListener('click', function () {
        if (playing) { stop(); return; }
        playing = true;
        chosen = true;
        advanced = 0;
        schedule();
      });
    }

    // Interest in the carousel ends the rotation, unless the visitor asked for it with play.
    function interest(e) {
      if (chosen || !playing) return;
      if (playBtn && e && e.target && playBtn.contains(e.target)) return;
      stop();
    }
    root.addEventListener('mouseenter', interest);
    root.addEventListener('focusin', interest);
    root.addEventListener('touchstart', interest, { passive: true });
    root.addEventListener('pointerdown', interest);

    document.addEventListener('visibilitychange', schedule);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        inView = entries[0].isIntersecting;
        schedule();
      }, { threshold: 0.5 }).observe(root);
    } else {
      inView = true;
    }

    root.setAttribute('data-carousel-ready', '');
    show(0);
    schedule();
  });

  // --- pricing calculator (pricing.html) --------------------------------------
  // The markup is generated by build_legal.py; the figures come from the JSON block #calc-data, which
  // is tools/prices.py CALCULATOR. Nothing in here carries a price of its own, and verify.py fails the
  // build if a figure in that block is not printed in the table on the same page. Since 2026-12-02 it is
  // four counts times four list prices: the service agreement has no tiers, bands or discounts.
  Array.prototype.forEach.call(document.querySelectorAll('[data-calculator]'), function (root) {
    var dataEl = document.getElementById('calc-data');
    var app = root.querySelector('.calc-app');
    if (!dataEl || !app) return;
    var P;
    try { P = JSON.parse(dataEl.textContent); } catch (e) { return; }

    function eur(n) {
      var r = Math.round(n * 100) / 100;
      var whole = Math.floor(r);
      var cents = Math.round((r - whole) * 100);
      return '€' + whole.toLocaleString('en') + (cents ? '.' + (cents < 10 ? '0' : '') + cents : '');
    }
    function num(id) {
      var el = document.getElementById(id);
      var n = el ? parseInt(el.value, 10) : 0;
      return isNaN(n) || n < 0 ? 0 : n;
    }
    function cell(text, cls) {
      var td = document.createElement('td');
      if (cls) td.className = cls;
      td.textContent = text;
      return td;
    }

    var LINES = [
      { name: 'WebScan', unit: 'website', id: 'calc-websites', price: P.webscan.website, later: false },
      { name: 'MailTrust', unit: 'domain', id: 'calc-domains', price: P.mailtrust.domain, later: false },
      { name: 'APIState, watched (coming soon)', unit: 'connection', id: 'calc-watch', price: P.apistate.watch, later: true },
      { name: 'APIState, restored (coming soon)', unit: 'connection', id: 'calc-restore', price: P.apistate.restore, later: true }
    ];

    function render() {
      var now = 0, later = 0;
      var tbody = root.querySelector('[data-out="lines"]');
      if (tbody) tbody.textContent = '';
      LINES.forEach(function (l) {
        var n = num(l.id), value = n * l.price;
        if (l.later) later += value; else now += value;
        if (!tbody || !n) return;
        var tr = document.createElement('tr');
        tr.appendChild(cell(l.name));
        tr.appendChild(cell(n + ' ' + l.unit + (n === 1 ? '' : 's')));
        tr.appendChild(cell(eur(l.price) + ' per ' + l.unit));
        tr.appendChild(cell(eur(value), 'num'));
        tbody.appendChild(tr);
      });
      var m = root.querySelector('[data-out="monthly"]');
      if (m) m.textContent = eur(now);
      var lt = root.querySelector('[data-out="later"]');
      if (lt) lt.textContent = eur(later);
    }

    root.addEventListener('input', render);
    root.addEventListener('change', render);
    app.hidden = false;
    root.setAttribute('data-calc-ready', '');
    render();
  });

  // --- tabs -----------------------------------------------------------------
  // Progressive: the markup ships with every panel visible and the tab strip
  // hidden by CSS. Only once this runs does the container get
  // [data-tabs-ready], which reveals the strip and lets us collapse the panels.
  // No script, no loss of content.
  Array.prototype.forEach.call(document.querySelectorAll('[data-tabs]'), function (root) {
    var tabs = [].slice.call(root.querySelectorAll('[role="tab"]'));
    var panels = [].slice.call(root.querySelectorAll('[role="tabpanel"]'));
    if (!tabs.length || tabs.length !== panels.length) return;

    function select(index, moveFocus) {
      tabs.forEach(function (tab, i) {
        var on = i === index;
        tab.setAttribute('aria-selected', String(on));
        tab.setAttribute('tabindex', on ? '0' : '-1');
        panels[i].hidden = !on;
      });
      if (moveFocus) tabs[index].focus();
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(i); });
      // Both axes are accepted. The set is a vertical rail on wide screens and
      // a wrapping row on narrow ones, so neither pair of arrows is "the wrong
      // one" — declaring a fixed aria-orientation would be wrong half the time.
      tab.addEventListener('keydown', function (e) {
        var next = null;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') next = (i + 1) % tabs.length;
        else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') next = (i - 1 + tabs.length) % tabs.length;
        else if (e.key === 'Home') next = 0;
        else if (e.key === 'End') next = tabs.length - 1;
        if (next === null) return;
        e.preventDefault();
        select(next, true);
      });
    });

    root.setAttribute('data-tabs-ready', '');

    // Deep links: /licensing.html#mailtrust opens that product's tab.
    var wanted = window.location.hash.replace('#', '');
    var start = 0;
    var deep = false;
    panels.forEach(function (panel, i) {
      if (panel.id === 'panel-' + wanted) { start = i; deep = true; }
    });
    select(start);
    // The hash names a panel, not an element the browser can find, so nothing
    // scrolled. On the pricing page the tabs sit well below the fold.
    if (deep) root.scrollIntoView({ block: 'start' });
  });
})();

/* ---------------------------------------------------------------- contact form
   Moved here from six inline <script> blocks on 2026-08-21. It was identical on
   every page carrying a form, so the same 2.7 KB shipped six times — and an
   inline script is the one thing that forces 'unsafe-inline' into a Content
   Security Policy. Out here it is cached once and script-src can be 'self'.

   It already guarded on the form's absence, so it is safe on every page. */
/* Same behaviour as the contact page: post when an endpoint is configured,
   otherwise compose a mailto and surface the text so a failed handoff is
   recoverable rather than silent. */
(function () {
  'use strict';
  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('cf-status');
  var thanks = document.getElementById('cf-thanks');
  var fallback = document.getElementById('cf-fallback');
  var submit = document.getElementById('cf-submit');
  var endpoint = (form.getAttribute('data-endpoint') || '').trim();
  // Stamped onto the form by build_nav.py from build_legal.CONTACT, so the address is written
  // down once. This was a literal '{contact}' -- a Python .format() placeholder that came along
  // when the handler moved out of the generated inline scripts, leaving every fallback mailto
  // pointing at the string "mailto:{contact}" instead of an address.
  var contact = (form.getAttribute('data-contact') || '').trim();

  function say(m) { status.textContent = m; }

  // ?topic=<key> preselects the matching <option data-topic="key">, so a "Tell me when it ships"
  // button on a product page lands on a form that already says what it is about. An unknown key,
  // or a page whose topic is a hidden input rather than a select, leaves the form as it was.
  var topicSelect = form.querySelector('select[name="topic"]');
  var wantTopic = (new URLSearchParams(window.location.search).get('topic') || '').toLowerCase();
  if (topicSelect && wantTopic) {
    Array.prototype.forEach.call(topicSelect.options, function (o) {
      if ((o.getAttribute('data-topic') || '') === wantTopic) o.selected = true;
    });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = form.elements.name.value.trim();
    if (!name) { say('A name helps.'); form.elements.name.focus(); return; }
    var email = form.elements.email.value.trim();
    if (!email || email.indexOf('@') < 1) {
      say('We need an email address to reply to.'); form.elements.email.focus(); return;
    }

    var body = [
      'Name: ' + name,
      'Email: ' + email,
      'Organisation: ' + (form.elements.org.value.trim() || '—'),
      'Request: ' + form.elements.topic.value,
      'Estate: ' + (form.elements.estate.value.trim() || '—'),
      '', form.elements.message.value.trim()
    ].join('\n');

    if (endpoint) {
      submit.disabled = true; say('Sending…');
      fetch(endpoint, { method: 'POST', headers: { 'Accept': 'application/json' },
                        body: new FormData(form) })
        .then(function (r) { if (!r.ok) throw new Error(r.status);
          form.hidden = true; thanks.hidden = false;
          thanks.setAttribute('tabindex', '-1'); thanks.focus(); })
        .catch(function () { submit.disabled = false;
          say('That did not send. Try again, or email us — your message is still in the form.'); });
      return;
    }

    if (!contact) {
      say('Could not open your mail client. Copy the message below and send it to us.');
      document.getElementById('cf-copy').value = body;
      fallback.hidden = false;
      return;
    }
    window.location.href = 'mailto:' + contact
      + '?subject=' + encodeURIComponent('SeQontrol — ' + form.elements.topic.value)
      + '&body=' + encodeURIComponent(body);
    say('Opening your mail client…');
    document.getElementById('cf-copy').value =
      'To: ' + contact + '\nSubject: SeQontrol — ' + form.elements.topic.value + '\n\n' + body;
    window.setTimeout(function () { fallback.hidden = false; }, 1200);
  });

  var copyBtn = document.getElementById('cf-copy-btn');
  if (copyBtn) copyBtn.addEventListener('click', function () {
    var box = document.getElementById('cf-copy');
    box.select();
    var done = function () { copyBtn.textContent = 'Copied'; };
    if (navigator.clipboard) navigator.clipboard.writeText(box.value).then(done, function () {});
    else { document.execCommand('copy'); done(); }
  });
})();
