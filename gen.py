"""Сайт «Крипто-банка» → projects/crypto-jar/site. Деплой: sh tools/deploy_jar.sh"""
import json, os, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
HOST = "https://kripto-banka.pages.dev"
PAYBIS = "https://go.salesdoubler.net/in/offer/3024?aid=114404"
TODAY = datetime.date.today().isoformat()
from urllib.parse import urlencode
_W = {"usdt": os.environ.get("WALLET_USDT_TRC20", ""), "ton": os.environ.get("WALLET_TON", ""), "btc": os.environ.get("WALLET_BTC", "")}
def demo(k):
    t = {"uk": "Підтримати розвиток Крипто-банки", "ru": "Поддержать развитие Крипто-банки", "en": "Support Crypto Jar development"}[k]
    q = {"t": t, "g": "100", "c": "usd", **{a: b for a, b in _W.items() if b}, "tusdt": "1", "s": "1795824000", "l": k}
    return "/j/?" + urlencode(q) if any(_W.values()) else ""

CSS = """*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f4f6fb;color:#16213a}
a{color:#2453d6}header,main,footer{max-width:760px;margin:0 auto;padding:16px}header{display:flex;justify-content:space-between;align-items:center}
.logo{font-weight:800;text-decoration:none;color:#16213a}.langs a{margin-left:10px;font-size:14px}h1{font-size:30px;line-height:1.2;margin:8px 0 12px}
.card{background:#fff;border-radius:16px;padding:20px;margin:16px 0;box-shadow:0 2px 10px rgba(20,30,60,.06)}
label{display:block;font-weight:600;margin:12px 0 4px}input,textarea,select{width:100%;padding:10px 12px;border:1px solid #ccd3e2;border-radius:10px;font:inherit;background:#fff}
textarea{min-height:70px}.row{display:flex;gap:10px}.row>*{flex:1}.hint{font-size:13px;color:#5b6680;margin-top:3px}
.btn{display:inline-block;background:#2453d6;color:#fff;border:0;border-radius:10px;padding:12px 18px;font:600 16px system-ui;cursor:pointer;text-decoration:none}
.btn.alt{background:#e8edfb;color:#2453d6}.out{word-break:break-all;background:#f0f3fa;border-radius:10px;padding:10px;font-size:14px;margin:6px 0 10px}
.bar{height:22px;background:#e6eaf3;border-radius:11px;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,#2453d6,#18b47b);width:0;transition:width 1s}
.big{font-size:34px;font-weight:800}.muted{color:#5b6680;font-size:14px}.addr{display:flex;gap:14px;align-items:center;border-top:1px solid #eef1f7;padding:14px 0}
.addr canvas,.addr img{width:110px;height:110px;flex:none}.addr code{word-break:break-all;font-size:13px}.err{color:#c0392b}
.warn{background:#fff7e6;border-radius:10px;padding:10px 12px;font-size:14px}.ad{font-size:14px}footer{font-size:13px;color:#5b6680}
details{margin:8px 0}summary{font-weight:600;cursor:pointer}"""

L = {
 "uk": dict(path="/", html="uk", name="Крипто-банка",
  title="Крипто-банка для збору донатів у USDT, TON і BTC — без реєстрації",
  desc="Створіть сторінку збору з прогрес-баром за 1 хвилину: донати в USDT (TRC20, TON), TON або Bitcoin напряму на ваш гаманець. Віджет для OBS, QR-коди, без реєстрації і комісій.",
  h1="Крипто-банка: збір донатів у USDT, TON і BTC",
  lead="Як банка monobank, але в крипті: вкажіть назву, ціль і свої адреси — отримаєте посилання на сторінку збору з прогрес-баром, QR-кодами та останніми донатами, а також віджет для OBS на стрім. Кошти йдуть напряму на ваш гаманець, сервіс нічого не зберігає і не бере комісії.",
  f=dict(form="Створити банку", t="Назва збору", tph="Наприклад: Дрон для 3-ї бригади", d="Опис (необов'язково)", g="Ціль", c="Валюта цілі",
   usdt="Адреса USDT TRC20 (Tron, починається з T)", ton="Адреса TON (UQ… / EQ…)", tusdt="Рахувати також USDT у мережі TON на цю адресу",
   btc="Адреса Bitcoin (bc1… / 1… / 3…)", s="Рахувати донати з дати", sh="Порожньо — усі надходження за весь час. Краще вказати дату старту збору або новий гаманець.",
   go="Отримати посилання", jar="Посилання на банку — діліться в соцмережах:", w="Віджет для OBS (Джерело → Браузер, 600×160):",
   open="Відкрити банку", need="Вкажіть хоча б одну адресу", badaddr="Перевірте адресу:", l="Мова сторінки збору"),
  faq=[("Це безпечно? Сервіс має доступ до моїх грошей?", "Ні. Ви вказуєте лише публічні адреси для отримання. Сайт читає надходження з публічних блокчейн-експлорерів (TronGrid, Toncenter, mempool.space). Приватні ключі й сід-фрази ніколи не потрібні — не вводьте їх ніде."),
   ("Як рахується сума?", "Сумуються всі вхідні перекази на ваші адреси з вказаної дати (USDT — 1:1 до долара, TON і BTC — за поточним курсом Coinbase). Дрібні перекази до $0.01 (спам) ігноруються. Якщо ви виводите кошти з гаманця, зібрана сума не зменшується."),
   ("Як додати віджет в OBS?", "Скопіюйте посилання на віджет, в OBS додайте Джерело → Браузер, вставте URL, розмір 600×160. Віджет оновлюється щохвилини й показує сповіщення про новий донат."),
   ("Скільки це коштує?", "Безкоштовно, без реєстрації і без комісії: донати йдуть напряму з гаманця донатора на ваш. Комісію мережі платить відправник (у TON — копійки, у TRC20 — близько $1–3)."),
   ("Де взяти адресу гаманця?", "Підійде будь-який некастодіальний гаманець (Trust Wallet, Tonkeeper, Telegram Wallet → TON Space, Exodus) або адреса для поповнення на біржі. Для зборів краще окремий новий гаманець — так донатори бачать чесну суму.")],
  more="Також: <a href=\"/ru/\">версія російською</a> · <a href=\"/en/\">English</a>"),
 "ru": dict(path="/ru/", html="ru", name="Крипто-банка",
  title="Крипто-банка для сбора донатов в USDT, TON и BTC — без регистрации",
  desc="Создайте страницу сбора с прогресс-баром за 1 минуту: донаты в USDT (TRC20, TON), TON или Bitcoin напрямую на ваш кошелёк. Виджет для OBS, QR-коды, без регистрации и комиссий.",
  h1="Крипто-банка: сбор донатов в USDT, TON и BTC",
  lead="Как банка monobank, но в крипте: укажите название, цель и свои адреса — получите ссылку на страницу сбора с прогресс-баром, QR-кодами и последними донатами, а также виджет для OBS на стрим. Деньги идут напрямую на ваш кошелёк, сервис ничего не хранит и не берёт комиссию.",
  f=dict(form="Создать банку", t="Название сбора", tph="Например: Ноутбук для учёбы", d="Описание (необязательно)", g="Цель", c="Валюта цели",
   usdt="Адрес USDT TRC20 (Tron, начинается с T)", ton="Адрес TON (UQ… / EQ…)", tusdt="Считать также USDT в сети TON на этот адрес",
   btc="Адрес Bitcoin (bc1… / 1… / 3…)", s="Считать донаты с даты", sh="Пусто — все поступления за всё время. Лучше указать дату старта сбора или завести новый кошелёк.",
   go="Получить ссылку", jar="Ссылка на банку — делитесь в соцсетях:", w="Виджет для OBS (Источник → Браузер, 600×160):",
   open="Открыть банку", need="Укажите хотя бы один адрес", badaddr="Проверьте адрес:", l="Язык страницы сбора"),
  faq=[("Это безопасно? У сервиса есть доступ к моим деньгам?", "Нет. Вы указываете только публичные адреса для получения. Сайт читает поступления из публичных блокчейн-эксплореров (TronGrid, Toncenter, mempool.space). Приватные ключи и сид-фразы никогда не нужны — не вводите их нигде."),
   ("Как считается сумма?", "Суммируются все входящие переводы на ваши адреса с указанной даты (USDT — 1:1 к доллару, TON и BTC — по текущему курсу Coinbase). Мелкие переводы до $0.01 (спам) игнорируются. Если вы выводите деньги с кошелька, собранная сумма не уменьшается."),
   ("Как добавить виджет в OBS?", "Скопируйте ссылку на виджет, в OBS добавьте Источник → Браузер, вставьте URL, размер 600×160. Виджет обновляется раз в минуту и показывает уведомление о новом донате."),
   ("Сколько это стоит?", "Бесплатно, без регистрации и без комиссии: донаты идут напрямую с кошелька донатера на ваш. Комиссию сети платит отправитель (в TON — копейки, в TRC20 — около $1–3)."),
   ("Где взять адрес кошелька?", "Подойдёт любой некастодиальный кошелёк (Trust Wallet, Tonkeeper, Telegram Wallet → TON Space, Exodus) или адрес пополнения на бирже. Для сборов лучше отдельный новый кошелёк — так донатеры видят честную сумму.")],
  more="Также: <a href=\"/\">українською</a> · <a href=\"/en/\">English</a>"),
 "en": dict(path="/en/", html="en", name="Crypto Jar",
  title="Crypto Jar — free crypto donation page & OBS goal widget (USDT, TON, BTC)",
  desc="Create a fundraising page with a live progress bar in 1 minute: donations in USDT (TRC20, TON), TON or Bitcoin straight to your own wallet. OBS goal widget, QR codes, no sign-up, no fees.",
  h1="Crypto Jar: collect donations in USDT, TON and BTC",
  lead="Enter a title, a goal and your wallet addresses — get a shareable fundraising page with a live progress bar, QR codes and latest donations, plus a goal widget for OBS. Funds go straight to your wallet: the service never holds money and takes no fees.",
  f=dict(form="Create a jar", t="Fundraiser title", tph="e.g. New microphone for the stream", d="Description (optional)", g="Goal", c="Goal currency",
   usdt="USDT TRC20 address (Tron, starts with T)", ton="TON address (UQ… / EQ…)", tusdt="Also count USDT on TON sent to this address",
   btc="Bitcoin address (bc1… / 1… / 3…)", s="Count donations since", sh="Empty — all incoming transfers ever. Better: set the start date or use a fresh wallet.",
   go="Get links", jar="Jar link — share it anywhere:", w="OBS widget (Source → Browser, 600×160):",
   open="Open the jar", need="Add at least one address", badaddr="Check the address:", l="Jar page language"),
  faq=[("Is it safe? Does the service control my money?", "No. You only enter public receiving addresses. The site reads incoming transfers from public block explorers (TronGrid, Toncenter, mempool.space). Never enter private keys or seed phrases anywhere."),
   ("How is the total calculated?", "All incoming transfers to your addresses since the chosen date are summed (USDT 1:1 to USD, TON and BTC at the current Coinbase rate). Dust under $0.01 is ignored. Withdrawing from the wallet does not reduce the raised total."),
   ("How do I add the widget to OBS?", "Copy the widget link, add Source → Browser in OBS, paste the URL, size 600×160. It refreshes every minute and shows an alert on each new donation."),
   ("How much does it cost?", "Free, no sign-up, no platform fee: donations go wallet-to-wallet. The sender pays the network fee (cents on TON, about $1–3 on TRC20)."),
   ("Where do I get a wallet address?", "Any self-custody wallet works (Trust Wallet, Tonkeeper, Telegram Wallet → TON Space, Exodus) or an exchange deposit address. A fresh wallet per fundraiser lets donors see an honest total.")],
  more="Also: <a href=\"/\">Українська</a> · <a href=\"/ru/\">Русский</a>"),
}

COUNTER = """<script>(function(){try{var r=document.referrer||"";navigator.sendBeacon("https://hits.kraiw.workers.dev/h?s=cryptojar&p="+encodeURIComponent(location.pathname)+"&r="+encodeURIComponent(r))}catch(e){}})()</script>"""

FORM_JS = """<script>
(function(){var RE={usdt:/^T[1-9A-HJ-NP-Za-km-z]{33}$/,ton:/^(?:[EUk0]Q[A-Za-z0-9_-]{46}|-?\\d:[0-9a-fA-F]{64})$/,btc:/^(?:bc1[02-9ac-hj-np-z]{25,62}|[13][1-9A-HJ-NP-Za-km-z]{25,34})$/};
var f=document.getElementById('jf'),o=document.getElementById('jo'),e=document.getElementById('je');
f.onsubmit=function(ev){ev.preventDefault();e.textContent='';var q=new URLSearchParams(),any=0;
['t','d','g','c','l'].forEach(function(k){var v=f[k].value.trim();if(v)q.set(k,v)});
for(var k in RE){var v=f[k].value.trim();if(!v)continue;if(!RE[k].test(v)){e.textContent=f.dataset.bad+' '+v;return}q.set(k,v);any=1}
if(!any){e.textContent=f.dataset.need;return}
if(f.tusdt.checked&&f.ton.value.trim())q.set('tusdt','1');
if(f.s.value)q.set('s',Math.floor(new Date(f.s.value+'T00:00:00').getTime()/1000));
var j=location.origin+'/j/?'+q,w=location.origin+'/w/?'+q;
document.getElementById('ju').textContent=j;document.getElementById('wu').textContent=w;document.getElementById('jl').href=j;o.hidden=false;
try{navigator.sendBeacon('https://hits.kraiw.workers.dev/h?s=cryptojar&p='+encodeURIComponent(location.pathname+'#create')+'&r=')}catch(x){}
o.scrollIntoView({behavior:'smooth'})};
document.querySelectorAll('[data-copy]').forEach(function(b){b.onclick=function(){navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent);b.textContent='✓'}})})();
</script>"""


def head(title, desc, path, lang, noindex=False, alt=True):
    alts = "".join(f'<link rel="alternate" hreflang="{v["html"]}" href="{HOST}{v["path"]}">' for v in L.values()) if alt else ""
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{desc}">'
            + ('<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{HOST}{path}">{alts}')
            + f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
            f'<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🫙</text></svg>">'
            f'<style>{CSS}</style></head><body>')


def landing(k):
    v, f = L[k], L[k]["f"]
    langs = " ".join(f'<a href="{L[x]["path"]}">{x.upper()}</a>' for x in L if x != k)
    faq_ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": v["name"], "url": HOST + v["path"], "applicationCategory": "FinanceApplication",
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "inLanguage": v["html"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in v["faq"]]}]}
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in v["faq"])
    lopt = "".join(f'<option value="{x}"{" selected" if x == k else ""}>{L[x]["html"].upper()}</option>' for x in L)
    copy = {"uk": "Копіювати", "ru": "Копировать", "en": "Copy"}[k]
    cur = "uah" if k == "uk" else "usd"
    html = head(v["title"], v["desc"], v["path"], v["html"]) + f"""
<header><a class="logo" href="{v['path']}">🫙 {v['name']}</a><nav class="langs">{langs}</nav></header><main>
<h1>{v['h1']}</h1><p>{v['lead']}</p>
<form class="card" id="jf" data-need="{f['need']}" data-bad="{f['badaddr']}"><h2 style="margin-top:0">{f['form']}</h2>
<label>{f['t']}</label><input name="t" maxlength="120" placeholder="{f['tph']}" required>
<label>{f['d']}</label><textarea name="d" maxlength="600"></textarea>
<div class="row"><div><label>{f['g']}</label><input name="g" type="number" min="0" step="any" placeholder="1000"></div>
<div><label>{f['c']}</label><select name="c"><option value="usd"{' selected' if cur == 'usd' else ''}>USD $</option><option value="uah"{' selected' if cur == 'uah' else ''}>UAH ₴</option><option value="eur">EUR €</option></select></div></div>
<label>{f['usdt']}</label><input name="usdt" autocomplete="off" spellcheck="false">
<label>{f['ton']}</label><input name="ton" autocomplete="off" spellcheck="false">
<label style="font-weight:400"><input type="checkbox" name="tusdt" checked style="width:auto"> {f['tusdt']}</label>
<label>{f['btc']}</label><input name="btc" autocomplete="off" spellcheck="false">
<div class="row"><div><label>{f['s']}</label><input name="s" type="date"><div class="hint">{f['sh']}</div></div>
<div><label>{f['l']}</label><select name="l">{lopt}</select></div></div>
<p class="err" id="je"></p><button class="btn">{f['go']}</button></form>
<div class="card" id="jo" hidden><b>{f['jar']}</b><div class="out" id="ju"></div><button class="btn alt" type="button" data-copy="ju">{copy}</button> <a class="btn" id="jl" target="_blank">{f['open']}</a>
<p><b>{f['w']}</b></p><div class="out" id="wu"></div><button class="btn alt" type="button" data-copy="wu">{copy}</button></div>
<div class="card"><h2 style="margin-top:0">FAQ</h2>{faq}</div>
{('<p>' + {'uk':'Приклад банки:','ru':'Пример банки:','en':'Example jar:'}[k] + f' <a href="{demo(k)}">' + {'uk':'збір на розвиток цього сервісу','ru':'сбор на развитие этого сервиса','en':'a fundraiser for this service'}[k] + '</a> 🫙</p>') if demo(k) else ''}
<p class="muted">{v['more']}</p></main>
<footer>© {v['name']} · <a href="https://github.com/kraiwen23/crypto-jar/issues">GitHub / support</a></footer>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>{FORM_JS}{COUNTER}</body></html>"""
    return html


JAR = head("Крипто-банка", "Збір донатів у крипті", "/j/", "uk", noindex=True) + f"""
<header><a class="logo" href="/" id="home">🫙 Крипто-банка</a><span class="muted" id="upd"></span></header><main>
<div id="bad" class="card err" hidden></div>
<div class="card" id="box"><h1 id="tt"></h1><p id="dd" style="white-space:pre-wrap"></p>
<div class="big" id="sum">…</div><div class="muted" id="gl"></div><div class="bar" style="margin:10px 0"><i id="bar"></i></div><div class="muted" id="sub"></div>
<div style="margin-top:12px"><a class="btn" id="tg" target="_blank" rel="noopener"></a> <button class="btn alt" id="cp"></button></div></div>
<div class="card" id="addrs"></div>
<div class="card"><h2 style="margin-top:0" id="rh"></h2><div id="rc"></div></div>
<div class="card ad"><a href="{PAYBIS}" target="_blank" rel="sponsored noopener" id="buy"></a> <span class="muted" id="adl"></span></div>
<p class="warn" id="warn"></p>
<p style="text-align:center"><a class="btn" id="mk" href="/"></a></p>
<p class="muted" style="text-align:center"><a id="rep" href="https://github.com/kraiwen23/crypto-jar/issues/new?title=Report" target="_blank" rel="nofollow"></a></p></main>
<script src="/js/qrcode.js"></script><script src="/js/jar.js"></script>
<script>
(function(){{var J=CJ.J,t=CJ.t,$=function(i){{return document.getElementById(i)}};
var home=CJ.lang==='uk'?'/':'/'+CJ.lang+'/';$('home').href=home;$('mk').href=home+'?ref=jar';$('mk').textContent='🫙 '+t.create;
document.documentElement.lang=CJ.lang==='uk'?'uk':CJ.lang;
if(!CJ.valid()){{$('bad').hidden=false;$('bad').textContent=t.bad;$('box').hidden=true;return}}
document.title=(J.title||'Crypto jar')+' — 🫙';$('tt').textContent=J.title||'🫙';$('dd').textContent=J.desc;
$('rh').textContent=t.recent;$('buy').textContent=t.buy;$('adl').textContent='('+t.ad+')';$('warn').textContent=t.warn;$('rep').textContent=t.report;
$('tg').textContent='✈️ '+t.share;$('tg').href='https://t.me/share/url?url='+encodeURIComponent(location.href)+'&text='+encodeURIComponent(J.title);
$('cp').textContent=t.copy;$('cp').onclick=function(){{navigator.clipboard.writeText(location.href);$('cp').textContent=t.copied}};
var A=[];if(J.usdt)A.push(['USDT TRC20',J.usdt,t.only+'USDT · Tron (TRC20)']);if(J.ton)A.push([J.tusdt?'TON / USDT TON':'TON',J.ton,(J.tusdt?'TON, USDT · ':'')+'TON '+t.net]);if(J.btc)A.push(['Bitcoin',J.btc,'BTC · Bitcoin '+t.net]);
$('addrs').innerHTML=A.map(function(a,i){{return '<div class="addr"><div id="q'+i+'"></div><div><b>'+a[0]+'</b><div class="muted">'+CJ.esc(a[2])+'</div><code>'+CJ.esc(a[1])+'</code><br><button class="btn alt" style="padding:6px 12px;margin-top:6px" data-a="'+CJ.esc(a[1])+'">'+t.copy+'</button></div></div>'}}).join('');
A.forEach(function(a,i){{try{{var q=qrcode(0,'M');q.addData(a[1]);q.make();$('q'+i).innerHTML=q.createImgTag(4,0)}}catch(e){{}}}});
document.querySelectorAll('[data-a]').forEach(function(b){{b.onclick=function(){{navigator.clipboard.writeText(b.dataset.a);b.textContent=t.copied}}}});
function draw(d){{$('sum').textContent=CJ.fmt(d.sum,J.cur);$('gl').textContent=J.goal?t.raised+' '+t.of+' '+CJ.fmt(J.goal,J.cur)+' · '+Math.floor(d.pct)+'%':t.raised;
$('bar').style.width=(J.goal?d.pct:100)+'%';var parts=[];for(var k in d.totals)if(d.totals[k])parts.push((+d.totals[k].toFixed(k==='btc'?6:2))+' '+k.replace('usdt_trc20','USDT TRC20').replace('usdt_ton','USDT TON').toUpperCase().replace('USDT TRC20','USDT TRC20'));
$('sub').textContent=(parts.join(' + ')||'')+(J.since?' · '+t.since+' '+new Date(J.since*1000).toLocaleDateString():'')+(d.partial?' · '+t.partial:'');
$('rc').innerHTML=d.recent.length?d.recent.map(function(r){{return '<div class="addr" style="padding:8px 0"><b>+'+(+r.a.toFixed(r.c==='BTC'?6:2))+' '+r.c+'</b><span class="muted">'+CJ.ago(r.t)+'</span></div>'}}).join(''):'<p class="muted">'+t.none+'</p>';
$('upd').textContent=t.upd+' '+new Date().toLocaleTimeString().slice(0,5)}}
function tick(){{CJ.load('p').then(draw).catch(function(){{$('upd').textContent=t.err}})}}
tick();setInterval(tick,90000);CJ.hit('/j/')}})();
</script></body></html>"""

WIDGET = """<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Crypto jar widget</title>
<style>html,body{margin:0;background:transparent;font:600 20px system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#fff;overflow:hidden}
.w{padding:14px 18px;background:rgba(10,16,32,.72);border-radius:18px;width:560px;text-shadow:0 1px 2px #000}.light .w{background:rgba(255,255,255,.9);color:#16213a;text-shadow:none}
.tt{font-size:20px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nums{display:flex;justify-content:space-between;font-size:18px;margin:6px 0}
.bar{height:22px;background:rgba(255,255,255,.25);border-radius:11px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#4f7cff,#22d39a);transition:width 1.5s}
.al{position:fixed;left:18px;top:4px;right:18px;background:#22d39a;color:#062016;border-radius:14px;padding:16px;font-size:24px;text-align:center;transform:translateY(-150%);transition:transform .5s;text-shadow:none}
.al.on{transform:none}.ft{font-size:11px;opacity:.6;margin-top:4px}</style></head><body>
<div class="w"><div class="tt" id="tt"></div><div class="nums"><span id="s">…</span><span id="g"></span></div><div class="bar"><i id="b"></i></div><div class="ft">🫙 kripto-banka.pages.dev</div></div>
<div class="al" id="al"></div>
<script src="/js/jar.js"></script><script>
(function(){var J=CJ.J,$=function(i){return document.getElementById(i)},seen=null,p=new URLSearchParams(location.search);
if(p.get('th')==='light')document.body.className='light';$('tt').textContent=J.title||'🫙';
function draw(d){$('s').textContent=CJ.fmt(d.sum,J.cur);$('g').textContent=J.goal?CJ.fmt(J.goal,J.cur)+' · '+Math.floor(d.pct)+'%':'';$('b').style.width=(J.goal?d.pct:100)+'%';
var top=d.recent[0],key=top?top.c+top.t+top.a:'';if(seen!==null&&key&&key!==seen){$('al').textContent='🎉 +'+(+top.a.toFixed(top.c==='BTC'?6:2))+' '+top.c;$('al').className='al on';setTimeout(function(){$('al').className='al'},7000)}seen=key}
function tick(){if(CJ.valid())CJ.load('w').then(draw).catch(function(){})}
tick();setInterval(tick,60000);CJ.hit('/w/')})();
</script></body></html>"""


def main():
    os.makedirs(SITE, exist_ok=True)
    pages = []
    for k, v in L.items():
        d = os.path.join(SITE, v["path"].strip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(landing(k))
        pages.append(v["path"])
    for sub, html in (("j", JAR), ("w", WIDGET)):
        os.makedirs(os.path.join(SITE, sub), exist_ok=True)
        open(os.path.join(SITE, sub, "index.html"), "w").write(html)
    open(os.path.join(SITE, "404.html"), "w").write(head("404", "", "/404", "uk", noindex=True, alt=False) +
        '<main><h1>404</h1><p><a href="/">🫙 Крипто-банка</a></p></main></body></html>')
    open(os.path.join(SITE, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /j/\nDisallow: /w/\nSitemap: {HOST}/sitemap.xml\n")
    open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{HOST}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in pages) + "</urlset>")
    open(os.path.join(SITE, "3f9c2a7e5b1d4c8a9e6f0b2d7a4c1e5f.txt"), "w").write("3f9c2a7e5b1d4c8a9e6f0b2d7a4c1e5f")
    print(f"ok {len(pages)} landings + j/ w/")


if __name__ == "__main__":
    main()
