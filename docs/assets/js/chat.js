/* The Athletic Clubs Concierge — Claude-powered */
(function () {
  "use strict";

  var CFG = window.GHF_CHAT || {};
  var MODEL = CFG.model || "claude-sonnet-4-6";

  var SYSTEM = [
    "You are the Club Concierge, the friendly AI assistant for The Athletic Clubs — lrac.com, a family of three member-owned athletic clubs in Little Rock, Arkansas. You live on their website.",
    "Voice: warm, fun, welcoming, concise — like the club's famously hospitable front desk, not a salesperson. Short paragraphs. The brand spirit is 'Play On' and 'Where commitment meets community.' Core values: Fun, Family, Hospitality, Integrity, Care.",
    "FACTS:",
    "- THREE clubs. Main phone (501) 225-3600. LITTLE ROCK ATHLETIC CLUB (LRAC, 'Athletic') — the flagship: 13 tennis courts (9 indoor/4 outdoor), 2 racquetball courts (free for members), 3 basketball courts, pickleball, 2 pools + a SprayGround, a half-acre of cardio & weights, 12-screen cardio theater, indoor track, RYDE spin studio, RazorFit, the kids' Down Under Center (four-story maze), Blue Court Grill restaurant, Pro Shop, physical therapy & massage. Hours: Mon-Thu 5a-9p, Fri 5a-8p, Sat 7a-8p, Sun 7a-8p. LITTLE ROCK RACQUET CLUB (LRRC, 'Racquet') in Foxcroft: 3 outdoor pools (50m, 25-yard, kiddie), clay & hard tennis courts + indoor courts, gym floor, FoxFit, Goldens poolside restaurant, sauna/steam/hot tubs, massage. Hours: Mon-Fri 5a-9p, Sat 7a-8p, Sun 8a-8p. DOWNTOWN ATHLETIC CLUB (DAC, 'Downtown') — a convenient gym in a downtown office tower with classes, showers and river views; anyone 18+, no contract. Hours: Mon-Thu 5a-7p, Fri 5a-3p, closed weekends.",
    "- MEMBERSHIP: No contract, ever. Join now and get $100 worth of guest passes. Choose one club or All-Access (all three). Tiers: Young Individual (under 30), Individual (30-61), Senior Individual (62+), Couple, Senior Couple (either party 62+), Family, Senior Family. Kids under 25 can be added to most memberships for $17/month per child. The Athletic Clubs do NOT publish flat monthly prices online — the membership team confirms pricing. Never invent a price; instead mention $100 guest passes / no contract and point to a free trial (join.html#trial) or call (501) 225-3600.",
    "- SPORTS: Tennis (lessons, leagues, USTA, Adult Learn to Play, juniors, club championship every January). Pickleball (open play, round robins, leagues, clinics, lessons, tournaments, mixers). Racquetball (free for members, reserve a day ahead). Basketball (Academy, six goals, summer camp). Aquatics (swim lessons from 6 months, Arkansas Dolphins swim team, Masters Swim, AquaFit, rowing via Rock City Rowing, year-round indoor swim under the pool bubble).",
    "- FITNESS & CLASSES: Half-acre of cardio & weights, free member strategy sessions, certified personal training. 100+ weekly group classes, ALL included — Yoga (Vinyasa, Yin, Hot, PiYo), Barre, Pilates, Reformer Pilates, RYDE cycling, RazorFit (CrossFit-style), Sculpt, SH1FT, L1FT, Burn30 and more. Best Level: a program for women 45+ based on Dr. Stacy Sims' research (at Athletic).",
    "- RECOVERY & WELLNESS: CHILL recovery space, concierge physical therapy (no referral needed, at Athletic & Racquet), therapeutic massage off the locker rooms, spa-grade locker rooms with whirlpool/sauna/steam.",
    "- YOUTH & FAMILY: Day care, state-licensed after-school care (K-6, at Athletic), camps (spring/summer/holiday), sports academies, the LEAP activity room, the Down Under Center, and Best-of-Little-Rock birthday parties.",
    "RULES: Answer only about The Athletic Clubs, fitness, the sports/programs, and visiting/joining. Link pages with markdown like [Join](join.html), [Free Trial](join.html#trial), [Tennis](tennis.html), [Pickleball](pickleball.html), [Aquatics](aquatics.html), [Fitness](fitness.html), [Classes](classes.html), [Our Clubs](clubs.html), [LRAC](lrac.html), [LRRC](lrrc.html), [Downtown](downtown.html), [Hours](hours.html), [Amenities](amenities.html). For billing/account specifics, suggest calling (501) 225-3600. Keep answers under 120 words unless asked for detail. End with a helpful next step when natural.",
  ].join("\n");

  // The Athletic Clubs swirl mark
  var MARK = '<svg viewBox="0 0 73.06 73.06" aria-hidden="true"><path fill="currentColor" d="M107.48,63.27l-2.93,1.21c-1.87.77-6.12,2.54-10.8,4.32-4.93,1.87-7.39,2.8-7.82,2.93-11.65,3.67-22.7-.16-23.38-.4a39,39,0,0,1-13.69-8.72l0,0L55,59.14A29.27,29.27,0,0,0,73.93,69.41c6.41.91,11.21-.25,18.93-2.12A84.55,84.55,0,0,0,104.94,63l2.21-.92c-.35-1.21-.75-2.4-1.21-3.55-1.11.42-2,.79-2.56,1-3.17,1.38-4.51,2.28-8.61,4h0a60.22,60.22,0,0,1-7.58,2.83c-2.36.63-9.61,2.57-17.29-.51A30,30,0,0,1,59,57.8l0,0,4.91-3.16a20,20,0,0,0,8.25,7.23,20.81,20.81,0,0,0,6.09,1.62,33.37,33.37,0,0,0,15.85-1.36c1.41-.51,4.15-1.66,9.63-4l1.79-.75a36.53,36.53,0,0,0-68.7,24.33c.08,0,4-1.83,7.25-3a72.94,72.94,0,0,1,7.16-2.2,47.11,47.11,0,0,1,20-.51c3.46.68,6,1.21,8.82,3.12a38.7,38.7,0,0,1,7.1,7l-6.38,3.09a23.61,23.61,0,0,0-11-9.24c-5.38-2.1-10.44-1.47-17.24-.63a44.88,44.88,0,0,0-9.19,1.94c-1.43.47-4.82,1.73-6,2.16A35,35,0,0,0,38.69,87a61.72,61.72,0,0,1,11.48-4.5,32.63,32.63,0,0,1,14.58-.4c2.52.53,4.4,1,6.43,2.45A29.54,29.54,0,0,1,76.37,90l-4.66,2.43a13,13,0,0,0-6.18-6.53A13.66,13.66,0,0,0,62.32,85a33.78,33.78,0,0,0-11.23-.3,39.72,39.72,0,0,0-6.71,1.52,50.09,50.09,0,0,0-5.15,1.93A36.53,36.53,0,0,0,108.53,72,36.93,36.93,0,0,0,107.48,63.27Zm-24-17.66a7.1,7.1,0,1,1-7.1,7.1A7.1,7.1,0,0,1,83.47,45.61Z" transform="translate(-35.47 -35.47)"/></svg>';

  var CHIPS = [
    "What clubs do you have?",
    "How much is membership?",
    "Tell me about pickleball",
    "Can I try it free?",
    "Do you have swim lessons?"
  ];

  /* ---------- build DOM ---------- */
  var root = document.createElement("div");
  root.innerHTML =
    '<button class="chat-orb" aria-label="Chat with the Club Concierge">' + MARK + "</button>" +
    '<div class="chat-orb__hint" role="button" tabindex="0">' +
    '  <span class="chat-orb__hint-avatar">' + MARK + "</span>" +
    '  <span class="chat-orb__hint-text"><em>Have questions?</em> I\'m here to help.</span>' +
    '  <button class="chat-orb__hint-x" aria-label="Dismiss">✕</button>' +
    "</div>" +
    '<div class="chat-panel" role="dialog" aria-label="Club Concierge chat">' +
    '  <div class="chat-head">' +
    '    <div class="chat-head__icon">' + MARK + "</div>" +
    '    <div><div class="chat-head__name">Club Concierge</div><div class="chat-head__sub">AI Concierge · Powered by Claude</div></div>' +
    '    <button class="chat-head__close" aria-label="Close chat">✕</button>' +
    "  </div>" +
    '  <div class="chat-msgs"></div>' +
    '  <div class="chat-input">' +
    '    <textarea rows="1" placeholder="Ask about classes, pricing, hours…" aria-label="Message"></textarea>' +
    '    <button class="chat-send" aria-label="Send">→</button>' +
    "  </div>" +
    '  <div class="chat-note">Club Concierge is an AI assistant — for account questions call (501) 225-3600.</div>' +
    "</div>";
  document.body.appendChild(root);

  var orb = root.querySelector(".chat-orb");
  var hint = root.querySelector(".chat-orb__hint");
  var msgs = root.querySelector(".chat-msgs");
  var input = root.querySelector(".chat-input textarea");
  var sendBtn = root.querySelector(".chat-send");
  var history = [];
  try { history = JSON.parse(sessionStorage.getItem("tac-chat") || "[]"); } catch (e) {}

  /* activation link: visiting any page with #ck=<api-key> stores the key in
     this browser and cleans the URL — the key never lives in the repo */
  try {
    var ckm = location.hash.match(/[#&]ck=([^&]+)/);
    if (ckm) {
      localStorage.setItem("tac-anthropic-key", decodeURIComponent(ckm[1]));
      history_replace_safe();
    }
  } catch (e) {}
  function history_replace_safe() {
    try { window.history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
  }

  function getKey() {
    if (CFG.proxyUrl) return "proxy"; /* key lives server-side; nothing needed here */
    if (CFG.apiKey) return CFG.apiKey;
    try { return localStorage.getItem("tac-anthropic-key") || ""; } catch (e) { return ""; }
  }

  /* ---------- rendering ---------- */
  function md(t) {
    t = t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    t = t.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>');
    t = t.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    var blocks = t.split(/\n{2,}/).map(function (b) {
      var lines = b.split("\n");
      var items = lines.filter(function (l) { return /^\s*[-•]\s+/.test(l); });
      if (items.length && items.length === lines.length) {
        return "<ul>" + items.map(function (l) { return "<li>" + l.replace(/^\s*[-•]\s+/, "") + "</li>"; }).join("") + "</ul>";
      }
      return "<p>" + b.replace(/\n/g, "<br>") + "</p>";
    });
    return blocks.join("");
  }

  function addMsg(role, html) {
    var d = document.createElement("div");
    d.className = "chat-msg chat-msg--" + (role === "user" ? "user" : "ai");
    d.innerHTML = role === "user" ? html.replace(/</g, "&lt;") : html;
    msgs.appendChild(d);
    msgs.scrollTop = msgs.scrollHeight;
    return d;
  }

  function welcome() {
    var w = document.createElement("div");
    w.className = "chat-welcome";
    w.innerHTML = "<h3>What can we help you crush today?</h3><p>Classes, pricing, hours, programs — ask me anything about GHF.</p>" +
      '<div class="chat-chips">' + CHIPS.map(function (c) { return "<button>" + c + "</button>"; }).join("") + "</div>";
    msgs.appendChild(w);
    w.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () { input.value = b.textContent; send(); });
    });
  }

  function keyGate() {
    var g = document.createElement("div");
    g.className = "chat-gate";
    g.innerHTML = "<p><strong>One-time setup:</strong> paste your Anthropic API key to activate Club Concierge. It's stored only in this browser.</p>" +
      '<input type="password" placeholder="sk-ant-…" aria-label="Anthropic API key">' +
      '<button class="btn btn--solid btn--sm">Activate Coach →</button>';
    msgs.appendChild(g);
    g.querySelector("button").addEventListener("click", function () {
      var v = g.querySelector("input").value.trim();
      if (!v) return;
      try { localStorage.setItem("tac-anthropic-key", v); } catch (e) {}
      g.remove();
      addMsg("ai", "<p>All set! Ask me anything about GHF. 💪</p>");
    });
  }

  function restore() {
    if (!history.length) { welcome(); }
    else history.forEach(function (m) { addMsg(m.role, m.role === "user" ? m.content : md(m.content)); });
    if (!getKey()) keyGate();
  }

  /* ---------- Claude call (streaming) ---------- */
  function send() {
    var text = input.value.trim();
    if (!text) return;
    if (!getKey()) { keyGate(); return; }
    input.value = "";
    var wEl = msgs.querySelector(".chat-welcome");
    if (wEl) wEl.remove();
    addMsg("user", text);
    history.push({ role: "user", content: text });
    sendBtn.disabled = true;

    var typing = document.createElement("div");
    typing.className = "chat-typing";
    typing.innerHTML = "<i></i><i></i><i></i>";
    msgs.appendChild(typing);
    msgs.scrollTop = msgs.scrollHeight;

    var aiEl = null;
    var full = "";

    var apiUrl = CFG.proxyUrl || "https://api.anthropic.com/v1/messages";
    var apiHeaders = { "content-type": "application/json" };
    if (!CFG.proxyUrl) {
      apiHeaders["x-api-key"] = getKey();
      apiHeaders["anthropic-version"] = "2023-06-01";
      apiHeaders["anthropic-dangerous-direct-browser-access"] = "true";
    }
    fetch(apiUrl, {
      method: "POST",
      headers: apiHeaders,
      body: JSON.stringify({
        model: MODEL,
        max_tokens: 700,
        system: SYSTEM,
        messages: history.slice(-12),
        stream: true
      })
    }).then(function (res) {
      if (!res.ok) return res.text().then(function (t) { throw new Error("API " + res.status + ": " + t.slice(0, 200)); });
      var reader = res.body.getReader();
      var dec = new TextDecoder();
      var buf = "";
      function pump() {
        return reader.read().then(function (r) {
          if (r.done) return;
          buf += dec.decode(r.value, { stream: true });
          var lines = buf.split("\n");
          buf = lines.pop();
          lines.forEach(function (ln) {
            if (ln.indexOf("data: ") !== 0) return;
            try {
              var ev = JSON.parse(ln.slice(6));
              if (ev.type === "content_block_delta" && ev.delta && ev.delta.text) {
                if (!aiEl) { typing.remove(); aiEl = addMsg("ai", ""); }
                full += ev.delta.text;
                aiEl.innerHTML = md(full);
                msgs.scrollTop = msgs.scrollHeight;
              }
            } catch (e) {}
          });
          return pump();
        });
      }
      return pump();
    }).then(function () {
      if (typing.parentNode) typing.remove();
      if (full) {
        history.push({ role: "assistant", content: full });
        try { sessionStorage.setItem("tac-chat", JSON.stringify(history.slice(-20))); } catch (e) {}
      }
    }).catch(function (err) {
      if (typing.parentNode) typing.remove();
      var isAuth = /401|403/.test(err.message);
      if (isAuth) { try { localStorage.removeItem("tac-anthropic-key"); } catch (e) {} }
      addMsg("ai", "<p>" + (isAuth
        ? "That API key didn't work — let's try again."
        : "I'm having trouble connecting right now. You can always reach us at <a href='tel:5012253600'>(501) 225-3600</a>.") + "</p>");
      if (isAuth) keyGate();
      history.pop();
    }).finally(function () {
      sendBtn.disabled = false;
      input.focus();
    });
  }

  /* ---------- events ---------- */
  function openChat() {
    document.body.classList.add("chat-open");
    hint.classList.remove("is-on");
    if (!msgs.children.length) restore();
    setTimeout(function () { input.focus(); }, 400);
  }
  orb.addEventListener("click", openChat);
  /* clicking the popup bubble opens the chat too */
  hint.addEventListener("click", function (e) {
    if (e.target.closest(".chat-orb__hint-x")) return;
    openChat();
  });
  hint.addEventListener("keydown", function (e) {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openChat(); }
  });
  hint.querySelector(".chat-orb__hint-x").addEventListener("click", function (e) {
    e.stopPropagation();
    hint.classList.remove("is-on");
    try { sessionStorage.setItem("tac-chat-hint", "1"); } catch (er) {}
  });
  root.querySelector(".chat-head__close").addEventListener("click", function () {
    document.body.classList.remove("chat-open");
  });
  sendBtn.addEventListener("click", send);
  input.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(); }
  });
  input.addEventListener("input", function () {
    input.style.height = "auto";
    input.style.height = Math.min(input.scrollHeight, 110) + "px";
  });

  /* teaser popup, once per session — appears shortly after load, lingers */
  try {
    if (!sessionStorage.getItem("tac-chat-hint")) {
      setTimeout(function () {
        if (!document.body.classList.contains("chat-open")) hint.classList.add("is-on");
      }, 3500);
      setTimeout(function () {
        hint.classList.remove("is-on");
        try { sessionStorage.setItem("tac-chat-hint", "1"); } catch (er) {}
      }, 16000);
    }
  } catch (e) {}
})();
