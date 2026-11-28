# 🫙 Crypto Jar — free crypto donation page & OBS goal widget

**Live:** https://kripto-banka.pages.dev/en/ (Українська: https://kripto-banka.pages.dev/ · Русский: /ru/)

Create a fundraising page with a live progress bar in one minute — donations in **USDT (TRC20 / TON), TON or Bitcoin**
go straight to your own wallet. No sign-up, no custody, no platform fee.

- Shareable jar page: progress bar, QR codes, latest donations, Telegram share button
- OBS / Streamlabs browser-source widget (600×160) with a new-donation alert
- All jar data lives in the URL — nothing is stored server-side
- Totals come from public explorers: TronGrid, Toncenter, mempool.space; prices from Coinbase

## How it works
`site/` is a static site (Cloudflare Pages). `worker.js` is a Cloudflare Worker that sums incoming transfers
(`GET /api/jar?usdt=&ton=&tusdt=1&btc=&s=<unix since>`) and caches results for 60 s. If TronGrid rate-limits the worker,
the page falls back to querying TronGrid from the browser.

## Safety
The service never asks for private keys or seed phrases and never holds funds. It does **not** verify fundraisers —
donors should check who they donate to. Report abusive jars via [issues](https://github.com/kraiwen23/crypto-jar/issues).

License: MIT. QR code generation: [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) (MIT, Kazuhiko Arase).
