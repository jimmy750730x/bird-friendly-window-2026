<template>
  <div>
    <!-- 目擊野鳥撞窗急救指引 -->
    <section class="editorial-section rescue-section">
      <div
        class="rescue-photo-bg"
        :style="{ backgroundImage: `url(${assetPath('images/photos/bg-raptor-urban.webp')})` }"
        aria-hidden="true"
      ></div>
      <div class="editorial-container rescue-inner">
        <div class="rescue-head">
          <span class="section-kicker">Emergency Guide · 目擊撞窗怎麼辦？</span>
          <h2 class="section-title">發現受傷或昏厥野鳥的 3 個正確步驟</h2>
        </div>

        <div class="rescue-grid">
          <div class="rescue-step">
            <div class="rs-num font-serif">01</div>
            <h3 class="font-serif">紙箱靜置、勿餵食喝水</h3>
            <p>
              將昏厥或受傷的野鳥輕放入鋪有衛生紙、具透氣孔的暗色紙箱中靜置觀察 15–30 分鐘，
              <strong>切勿強行灌水或餵食</strong>，以免嗆傷造成二次傷害。
            </p>
          </div>

          <div class="rescue-step">
            <div class="rs-num font-serif">02</div>
            <h3 class="font-serif">聯繫在地野鳥救傷單位</h3>
            <p>
              若靜置後仍無法自行飛離、翅膀下垂或有明顯外傷，請儘速聯繫
              <strong>台北市野鳥學會救傷中心</strong>或各縣市野生動物救傷單位協助處理。
            </p>
          </div>

          <div class="rescue-step">
            <div class="rs-num font-serif">03</div>
            <h3 class="font-serif">拍照紀錄並協助公民回報</h3>
            <p>
              拍下鳥隻與周邊玻璃環境（含粉拓印或羽毛痕跡），上傳至
              <strong>「野鳥撞玻璃回報」</strong>社團，讓每一次傷亡都成為改善建築設計的關鍵證據。
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- 雜誌風致謝頁尾（融入飛翔猛禽意境攝影） -->
    <footer class="editorial-footer">
      <div
        class="footer-photo-bg"
        :style="{ backgroundImage: `url(${assetPath('images/photos/bg-kite-flying.webp')})` }"
        aria-hidden="true"
      ></div>
      <div class="editorial-container footer-inner">
        <div class="footer-top">
          <div class="footer-brand">
            <h3 class="font-serif footer-title">看見玻璃 ◎◎ 看見鳥</h3>
            <p class="footer-tagline">
              感謝 2026 年全台 90 處響應校園、國家公園、博物館與公民夥伴。<br />
              每一顆 5×5 公分的小白點，都是城市向自然遞出的溫柔善意。
            </p>
          </div>

          <div class="footer-logos">
            <div class="logo-card">
              <span class="logo-role">指導與共同主辦</span>
              <img :src="assetPath('images/logo-forest.png')" alt="農業部林業及自然保育署" />
            </div>
            <div class="logo-card">
              <span class="logo-role">執行與共同主辦</span>
              <img :src="assetPath('images/logo-wbst.png')" alt="社團法人台北市野鳥學會" />
            </div>
          </div>
        </div>

        <div class="footer-bottom">
          <span>© 2026 百家貼貼 — 友善窗戶改造公民行動計畫｜農業部林業及自然保育署 × 社團法人台北市野鳥學會</span>
          <span>所有呈現數據皆經去識別化與照片授權稽核</span>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { assetPath } from '../services/dataService';
</script>

<style scoped>
.rescue-section {
  position: relative;
  overflow: hidden;
}

.rescue-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: 35% 32%;
  opacity: 0.14;
  pointer-events: none;
  filter: grayscale(20%) contrast(0.95);
  mask-image: linear-gradient(180deg, transparent 0%, black 20%, black 85%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, black 20%, black 85%, transparent 100%);
}

.rescue-inner {
  position: relative;
  z-index: 2;
}

.rescue-head {
  margin-bottom: 28px;
}

.rescue-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.rescue-step {
  padding: 26px 24px;
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline);
  border-top: 3px solid var(--ink-primary);
}

.rs-num {
  font-size: 1.75rem;
  color: var(--accent-terracotta);
  margin-bottom: 10px;
}

.rescue-step h3 {
  font-size: 1.1rem;
  color: var(--ink-primary);
  margin-bottom: 10px;
}

.rescue-step p {
  font-size: 0.88rem;
  color: var(--ink-secondary);
  line-height: 1.8;
}

.editorial-footer {
  position: relative;
  overflow: hidden;
  background-color: var(--ink-primary);
  color: #E8E5DC;
  padding: 56px 0 32px;
}

.footer-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: 75% 45%;
  opacity: 0.16;
  pointer-events: none;
  mix-blend-mode: screen;
  filter: contrast(1.15) grayscale(35%);
}

.footer-inner {
  position: relative;
  z-index: 2;
}

.footer-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 36px;
  flex-wrap: wrap;
  padding-bottom: 36px;
  border-bottom: 1px solid rgba(247, 245, 240, 0.16);
}

.footer-title {
  font-size: 1.45rem;
  color: #F7F5F0;
  margin-bottom: 10px;
}

.footer-tagline {
  font-size: 0.9rem;
  color: rgba(247, 245, 240, 0.78);
  line-height: 1.8;
}

.footer-logos {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

.logo-card {
  background-color: #F7F5F0;
  padding: 12px 18px;
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.logo-role {
  font-size: 0.68rem;
  letter-spacing: 0.08em;
  color: var(--ink-muted);
}

.logo-card img {
  height: 32px;
  width: auto;
  object-fit: contain;
}

.footer-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  padding-top: 22px;
  font-size: 0.78rem;
  color: rgba(247, 245, 240, 0.62);
}

@media (max-width: 820px) {
  .rescue-grid {
    grid-template-columns: 1fr;
  }
}
</style>
