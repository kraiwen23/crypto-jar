/* Крипто-банка: общая логика страницы сбора (/j/) и OBS-виджета (/w/). Данные сбора — только в URL. */
(function () {
  var API = "https://crypto-jar.kraiw.workers.dev/api/jar";
  var USDT_TRC20 = "TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t";
  var T = {
    uk: { raised: "Зібрано", goal: "Ціль", of: "з", recent: "Останні донати", none: "Поки що донатів немає — будьте першим!",
      copy: "Копіювати", copied: "Скопійовано", send: "Надіслати", only: "Тільки ", net: "мережа", upd: "Оновлено",
      share: "Поділитися", create: "Створити свою крипто-банку", buy: "Немає крипти? Купити USDT/TON карткою (Paybis)",
      ad: "реклама", warn: "Сервіс не перевіряє організаторів зборів і не зберігає кошти: гроші йдуть напряму на адреси нижче. Перевіряйте, кому донатите.",
      report: "Поскаржитися на збір", err: "Не вдалося отримати дані з блокчейну, повтор через хвилину", bad: "Посилання на банку пошкоджене",
      ago: ["щойно", "хв тому", "год тому", "дн тому"], since: "з", donors: "донатів", partial: "показано останні транзакції" },
    ru: { raised: "Собрано", goal: "Цель", of: "из", recent: "Последние донаты", none: "Пока донатов нет — будьте первым!",
      copy: "Копировать", copied: "Скопировано", send: "Отправить", only: "Только ", net: "сеть", upd: "Обновлено",
      share: "Поделиться", create: "Создать свою крипто-банку", buy: "Нет крипты? Купить USDT/TON картой (Paybis)",
      ad: "реклама", warn: "Сервис не проверяет организаторов сборов и не хранит деньги: средства идут напрямую на адреса ниже. Проверяйте, кому донатите.",
      report: "Пожаловаться на сбор", err: "Не удалось получить данные из блокчейна, повтор через минуту", bad: "Ссылка на банку повреждена",
      ago: ["только что", "мин назад", "ч назад", "дн назад"], since: "с", donors: "донатов", partial: "показаны последние транзакции" },
    en: { raised: "Raised", goal: "Goal", of: "of", recent: "Latest donations", none: "No donations yet — be the first!",
      copy: "Copy", copied: "Copied", send: "Send", only: "Only ", net: "network", upd: "Updated",
      share: "Share", create: "Create your own crypto jar", buy: "No crypto? Buy USDT/TON with a card (Paybis)",
      ad: "ad", warn: "This service does not verify fundraisers and never holds funds: money goes directly to the addresses below. Check who you donate to.",
      report: "Report this fundraiser", err: "Could not load blockchain data, retrying in a minute", bad: "This jar link is broken",
      ago: ["just now", "min ago", "h ago", "d ago"], since: "since", donors: "donations", partial: "showing latest transactions" }
  };
  var SYM = { usd: "$", uah: "₴", eur: "€" };
  var p = new URLSearchParams(location.search);
  var lang = T[p.get("l")] ? p.get("l") : "uk";
  var t = T[lang];
  var J = {
    title: (p.get("t") || "").slice(0, 120), desc: (p.get("d") || "").slice(0, 600),
    goal: Math.max(0, parseFloat(p.get("g")) || 0), cur: SYM[p.get("c")] ? p.get("c") : "usd",
    usdt: (p.get("usdt") || "").trim(), ton: (p.get("ton") || "").trim(), tusdt: p.get("tusdt") === "1",
    btc: (p.get("btc") || "").trim(), since: parseInt(p.get("s"), 10) || 0, lang: lang
  };
  function fmt(v, cur) {
    var n = Math.round(v).toLocaleString(lang === "en" ? "en-US" : "uk-UA");
    return cur === "uah" ? n + " ₴" : SYM[cur] + n;
  }
  function ago(ts) {
    var s = Date.now() / 1000 - ts;
    if (s < 60) return t.ago[0];
    if (s < 3600) return Math.floor(s / 60) + " " + t.ago[1];
    if (s < 86400) return Math.floor(s / 3600) + " " + t.ago[2];
    return Math.floor(s / 86400) + " " + t.ago[3];
  }
  function trc20Direct(addr, since) {
    var u = "https://api.trongrid.io/v1/accounts/" + addr + "/transactions/trc20?only_to=true&limit=200&contract_address=" + USDT_TRC20 + (since ? "&min_timestamp=" + since * 1000 : "");
    return fetch(u).then(function (r) { return r.json(); }).then(function (d) {
      var total = 0, recent = [];
      (d.data || []).forEach(function (x) {
        var a = Number(x.value) / 1e6;
        if (x.to !== addr || a < 0.01) return;
        total += a;
        if (recent.length < 10) recent.push({ c: "USDT TRC20", a: a, t: Math.floor(x.block_timestamp / 1000) });
      });
      return { total: total, recent: recent };
    });
  }
  function load(src) {
    var q = new URLSearchParams();
    ["usdt", "ton", "btc"].forEach(function (k) { if (J[k]) q.set(k, J[k]); });
    if (J.tusdt) q.set("tusdt", "1");
    if (J.since) q.set("s", J.since);
    q.set("src", src);
    return fetch(API + "?" + q).then(function (r) { return r.json(); }).then(function (d) {
      if (!d.ok) throw new Error(d.error);
      if (d.errors && d.errors.usdt_trc20 && J.usdt) {
        return trc20Direct(J.usdt, J.since).then(function (x) {
          d.totals.usdt_trc20 = x.total;
          d.recent = d.recent.concat(x.recent).sort(function (a, b) { return b.t - a.t; }).slice(0, 10);
          if (d.prices) { d.usd += x.total * d.prices.usdt.usd; d.uah += x.total * d.prices.usdt.uah; d.eur += x.total * d.prices.usdt.eur; }
          delete d.errors.usdt_trc20;
          return d;
        });
      }
      return d;
    }).then(function (d) {
      d.sum = d[J.cur] || 0;
      d.pct = J.goal ? Math.min(100, d.sum / J.goal * 100) : 0;
      return d;
    });
  }
  function valid() { return !!(J.usdt || J.ton || J.btc); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
  function hit(path) {
    try { navigator.sendBeacon("https://hits.kraiw.workers.dev/h?s=cryptojar&p=" + encodeURIComponent(path) + "&r=" + encodeURIComponent(document.referrer || "")); } catch (e) {}
  }
  window.CJ = { J: J, t: t, lang: lang, load: load, fmt: fmt, ago: ago, valid: valid, esc: esc, hit: hit };
})();
