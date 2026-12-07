<template>
  <section class="editorial-section ba-section">
    <div
      class="ba-photo-bg"
      :style="{ backgroundImage: `url(${assetPath('images/photos/bg-barbet-bokeh.webp')})` }"
      aria-hidden="true"
    ></div>
    <div class="editorial-container ba-inner">
      <div class="ba-header">
        <div>
          <span class="section-kicker">Field Gallery · 改造實景紀實</span>
          <h2 class="section-title">Before / After 友善窗戶改造對比</h2>
        </div>
      </div>

      <!-- 反灰質感預告框架 -->
      <div class="ba-preview-wrapper" aria-label="Before 與 After 改造對比預告區">
        <div class="ba-grid">
          <div class="ba-card">
            <div class="ba-photo-mock before-mock">
              <div class="mock-label">BEFORE｜改造前</div>
              <div class="mock-desc">高反光落地玻璃倒映樹影</div>
            </div>
            <div class="ba-caption">
              <strong>校園與公共場域高風險窗戶</strong>
              <span>透明走廊、活動中心與水岸遊客中心大片玻璃</span>
            </div>
          </div>

          <div class="ba-card">
            <div class="ba-photo-mock after-mock">
              <div class="mock-dots"></div>
              <div class="mock-label">AFTER｜改造後</div>
              <div class="mock-desc">貼上 5×5 cm 友善靜電窗貼</div>
            </div>
            <div class="ba-caption">
              <strong>張貼完成後之實景樣貌</strong>
              <span>依授權僅展示同意公開之響應場域，並依約標註來源</span>
            </div>
          </div>
        </div>

        <!-- 中心柔和磨砂預告徽章 -->
        <div class="ba-overlay-badge">
          <div class="badge-title font-serif">After 實景照片陸續回收中</div>
          <p class="badge-sub">
            待全台響應場域回傳整理後，將於此開放左右拖曳對比畫廊（不含 22 處未授權公開之場域）。
          </p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { assetPath } from '../services/dataService';
</script>

<style scoped>
.ba-section {
  position: relative;
  overflow: hidden;
}

.ba-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: 70% 40%;
  opacity: 0.15;
  pointer-events: none;
  filter: saturate(0.75);
  mask-image: linear-gradient(180deg, transparent 0%, black 20%, black 80%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, black 20%, black 80%, transparent 100%);
}

.ba-inner {
  position: relative;
  z-index: 2;
}

.ba-header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 28px;
}

.coming-pill {
  display: inline-flex;
  align-items: center;
  padding: 6px 14px;
  background-color: #E7E5DE;
  color: #5C6660;
  border: 1px solid rgba(30, 58, 47, 0.16);
  border-radius: 999px;
  font-size: 0.82rem;
  font-weight: 600;
}

.ba-preview-wrapper {
  position: relative;
  border: 1px dashed var(--hairline-strong);
  background-color: #EFECE6;
  padding: 28px;
  overflow: hidden;
}

.ba-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
  filter: grayscale(88%) opacity(0.55);
  pointer-events: none;
  user-select: none;
}

.ba-card {
  background-color: #F7F5F0;
  border: 1px solid rgba(0, 0, 0, 0.08);
}

.ba-photo-mock {
  position: relative;
  aspect-ratio: 16 / 10;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 16px;
  text-align: center;
}

.before-mock {
  background: linear-gradient(140deg, #98A5A8 0%, #C2CAC8 50%, #86958B 100%);
  color: #2E3633;
}

.after-mock {
  background: linear-gradient(140deg, #A2B0B3 0%, #CBD2D0 50%, #92A197 100%);
  color: #2E3633;
}

.mock-dots {
  position: absolute;
  inset: 14%;
  background-image: radial-gradient(rgba(255, 255, 255, 0.9) 3.5px, transparent 4px);
  background-size: 24px 24px;
}

.mock-label {
  position: relative;
  z-index: 2;
  font-size: 0.74rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  padding: 3px 10px;
  background-color: rgba(255, 255, 255, 0.86);
  margin-bottom: 6px;
}

.mock-desc {
  position: relative;
  z-index: 2;
  font-size: 0.84rem;
  font-weight: 500;
}

.ba-caption {
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  font-size: 0.84rem;
  color: #5E6662;
}

.ba-overlay-badge {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  width: min(520px, calc(100% - 32px));
  background-color: rgba(247, 245, 240, 0.94);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border: 1px solid var(--hairline-strong);
  box-shadow: 0 12px 32px rgba(30, 58, 47, 0.12);
  padding: 24px 28px;
  text-align: center;
}

.badge-title {
  font-size: 1.2rem;
  color: var(--ink-primary);
  margin-bottom: 8px;
}

.badge-sub {
  font-size: 0.86rem;
  color: var(--ink-secondary);
  line-height: 1.75;
}

@media (max-width: 768px) {
  .ba-preview-wrapper {
    padding: 16px;
  }
  .ba-grid {
    grid-template-columns: 1fr;
    gap: 14px;
  }
  .ba-overlay-badge {
    position: relative;
    top: auto;
    left: auto;
    transform: none;
    width: 100%;
    margin-top: 16px;
    padding: 18px;
  }
}
</style>
