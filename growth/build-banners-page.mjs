import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const apps = JSON.parse(fs.readFileSync(path.join(root, 'growth/apps.json'), 'utf8'))
  .filter(app => app.platform.includes('android') && app.play);
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const cards = apps.map((app, index) => {
  const shareUrl = `https://mike-kor.github.io/install/${app.slug}/`;
  const icon = app.icon ? `<img class="app-icon" src="${esc(app.icon)}" alt="" loading="lazy">` : '';
  const partnerBadge = app.partnerBadge
    ? `<a class="partner-badge-link" href="${esc(app.partnerBadge.href)}" target="_blank" rel="sponsored noopener noreferrer" aria-label="${esc(app.partnerBadge.ariaLabel || app.partnerBadge.alt)}"><img src="${esc(app.partnerBadge.image)}" alt="${esc(app.partnerBadge.alt)}" width="200" height="52" loading="lazy"></a>`
    : '';
  const shareTitle = app.shareTitle || app.name;
  const status = app.stage.replace('Google Play · ', '');
  return `<article class="banner-card banner-${esc(app.slug)}">
  <a class="banner-card-link" href="${esc(app.play)}" target="_blank" rel="noopener" aria-label="${esc(shareTitle)} Google Play 열기">
    <div class="banner-art"><img class="art-image" src="${esc(app.art)}" alt="" loading="lazy">${icon}<span class="art-number">${String(index + 1).padStart(2, '0')}</span><span class="art-mark">${esc(app.short)}</span><span class="art-cta">GOOGLE PLAY로 이동 <b>↗</b></span></div>
    <div class="banner-caption"><div><h2>${esc(shareTitle)}</h2><p>${esc(app.hook)}</p></div><span class="stage">${esc(status)}</span></div>
  </a>
  <div class="share-row"><code>${esc(shareUrl)}</code><button type="button" class="copy-link" data-copy-url="${esc(shareUrl)}">공유 링크 복사</button>${partnerBadge}</div>
</article>`;
}).join('\n');

const html = `<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#111813">
<title>게임 배너 모음 | INDANG SOFT</title><meta name="description" content="INDANG SOFT Android 게임 배너 모음. 배너를 누르면 Google Play로 이동하고, 소개 페이지 링크도 복사할 수 있습니다."><link rel="canonical" href="https://mike-kor.github.io/banners/">
<meta property="og:type" content="website"><meta property="og:site_name" content="INDANG SOFT"><meta property="og:title" content="게임 배너 모음 | INDANG SOFT"><meta property="og:description" content="게임 배너를 누르면 Google Play로 바로 이동합니다."><meta property="og:url" content="https://mike-kor.github.io/banners/"><meta property="og:image" content="https://mike-kor.github.io/assets/promotions/technoking-banner.svg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/indang-succulent.svg" type="image/svg+xml"><link rel="stylesheet" href="/growth/banners.css?v=20261203-mangomarket-badge1"><script defer src="/growth/banners.js"></script></head><body>
<header><a class="brand" href="/"><img src="/assets/indang-succulent.svg" alt=""><span>INDANG <b>SOFT</b></span></a><a class="back-link" href="/#worlds">스튜디오 홈 <span>↗</span></a></header>
<main><section class="intro"><p class="eyebrow">GAME BANNERS <i>·</i> ${apps.length} ANDROID GAMES</p><h1>배너를 보고,<br><em>게임을 골라보세요.</em></h1><p class="lede">배너를 누르면 각 게임의 Google Play 페이지가 바로 열립니다.<br>테스트 앱은 참여 자격이 필요하거나 공개 범위에 따라 열리지 않을 수 있어요. 아래 공유 링크는 앱별 소개 페이지로 연결됩니다.</p></section>
<section class="banner-grid" aria-label="Android 게임 배너">${cards}</section>
<footer><a class="brand" href="/"><img src="/assets/indang-succulent.svg" alt=""><span>INDANG <b>SOFT</b></span></a><span>ANDROID · GOOGLE PLAY</span><a href="/app-privacy/">개인정보처리방침</a></footer><p class="copy-status" aria-live="polite"></p></main></body></html>`;

const out = path.join(root, 'banners', 'index.html');
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, html);
console.log(`Generated ${apps.length} Google Play game banners at /banners/.`);
