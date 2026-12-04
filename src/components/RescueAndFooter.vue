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
            <h3 class="font-serif">紙箱靜置、勿餵食與頻繁查看</h3>
            <p>
              將昏厥或受傷的野鳥輕放入鋪有衛生紙、具透氣孔的暗色紙箱，<strong>置於安靜陰涼處</strong>靜置觀察 15–30 分鐘。
              <strong>切勿頻繁開箱查看，也不可強行灌水或餵食</strong>；待野鳥恢復後，請移至遠離玻璃的開闊處野放。
            </p>
          </div>

          <div class="rescue-step">
            <div class="rs-num font-serif">02</div>
            <h3 class="font-serif">聯繫在地野鳥救傷單位</h3>
            <p>
              若靜置後仍無法飛離或有明顯外傷，雙北地區可聯繫
              <a href="https://www.facebook.com/wbstwbr" target="_blank" rel="noopener" class="rescue-link">台北市野鳥學會救傷中心</a>（02-8732-8891）；
              中南部與離島民眾可撥打 <strong>1959 動保專線</strong>，或聯繫各縣市政府動保／林業保育單位。
            </p>
          </div>

          <div class="rescue-step">
            <div class="rs-num font-serif">03</div>
            <h3 class="font-serif">拍照紀錄並協助公民回報</h3>
            <p>
              拍下鳥隻與周邊玻璃環境（含羽毛或撞擊留下的粉狀印痕），上傳至
              <a href="https://www.facebook.com/groups/birdwindowcollision/" target="_blank" rel="noopener" class="rescue-link">「野鳥撞玻璃回報」FB 社團</a>，
              讓每一次紀錄都成為推動建築改善的關鍵證據。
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
              感謝 2026 年全台 90 處響應的學校、國家公園、博物館與每一位公民夥伴。<br />
              謝謝你們為飛過城市的野鳥，留下一扇看得見的窗。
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
          <div class="footer-bottom-right">
            <span>民間住宅資料皆已去識別化；照片僅展示同意公開之場域</span>
            <button type="button" class="theme-switch-link" @click="$emit('toggle-theme')">
              <template v-if="theme === 'illustrated'">📷 切回攝影雜誌風（預設版）</template>
              <template v-else>🎨 預覽自然插畫風（第二版）</template>
            </button>
          </div>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { assetPath } from '../services/dataService';

defineProps({
  theme: {
    type: String,
    default: 'editorial',
  },
});

defineEmits(['toggle-theme']);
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

.rescue-link {
  color: var(--accent-terracotta-dark);
  font-weight: 600;
  text-decoration: underline;
  text-underline-offset: 3px;
}

.rescue-link:hover {
  color: var(--ink-primary);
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

.footer-bottom-right {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}

.theme-switch-link {
  background: rgba(247, 245, 240, 0.1);
  border: 1px solid rgba(247, 245, 240, 0.28);
  color: #F7F5F0;
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 0.75rem;
  letter-spacing: 0.03em;
  transition: background-color 0.2s, border-color 0.2s;
}

.theme-switch-link:hover {
  background: rgba(247, 245, 240, 0.2);
  border-color: rgba(247, 245, 240, 0.55);
}

@media (max-width: 820px) {
  .rescue-grid {
    grid-template-columns: 1fr;
  }
}
</style>
