<template>
  <section id="top" :class="['hero-section', { 'is-illustrated': theme === 'illustrated' }]">
    <!-- 第一版：柔和攝影氛圍背景（麻雀與柔焦灰綠散景） -->
    <div
      v-if="theme !== 'illustrated'"
      class="hero-photo-bg"
      :style="{ backgroundImage: `url(${assetPath('images/photos/bg-sparrow-bokeh.webp')})` }"
      aria-hidden="true"
    ></div>
    <!-- 第二版：水彩天空柔和渲染背景 -->
    <div v-else class="hero-watercolor-wash" aria-hidden="true"></div>
    <div class="dot-corner dot-grid-decor" aria-hidden="true"></div>

    <div class="editorial-container hero-grid">
      <!-- 左欄：雜誌編輯風標題區 -->
      <div class="hero-copy">
        <div class="issue-badge">2026 友善窗戶改造公民行動成果誌</div>

        <h1 class="hero-title font-serif">
          看見玻璃<br />
          <span class="dot-eyes" aria-hidden="true">
            <span class="ring"><span></span></span>
            <span class="ring"><span></span></span>
          </span>
          看見鳥
        </h1>

        <p class="hero-en">Bird-Friendly Window · Citizen Action Report</p>

        <p class="hero-desc">
          對野鳥而言，透明或映出藍天樹影的玻璃是一道看不見的隱形高牆。
          2026 年，<strong>農業部林業及自然保育署</strong>與<strong>社團法人台北市野鳥學會</strong>共同發起「百家貼貼」計畫，
          號召全台從偏鄉校園到故宮的 <strong>{{ summary.totalApplications }} 處場域</strong>響應，
          並陸續張貼符合防撞原則的 5×5 公分白色圓點，為城市野鳥留下一扇看得見的窗。
        </p>

        <div class="hero-actions">
          <a href="#action" class="btn-primary">探索全台行動地圖 →</a>
          <a href="#science" class="btn-ghost">體驗防撞光學模擬</a>
        </div>

        <div class="co-organizers">
          <span class="co-label">共同推動</span>
          <div class="co-logos">
            <img :src="assetPath('images/logo-forest.png')" alt="農業部林業及自然保育署" class="co-logo" />
            <span class="co-sep">×</span>
            <img :src="assetPath('images/logo-wbst.png')" alt="社團法人台北市野鳥學會" class="co-logo" />
          </div>
        </div>
      </div>

      <!-- 右欄：第一版為攝影窗景＋手繪鳥；第二版為水彩手繪窗景插畫 -->
      <div class="hero-visual">
        <figure class="visual-figure">
          <div v-if="theme === 'illustrated'" class="illustrated-frame">
            <img
              :src="assetPath('images/illustrated-hero.webp')"
              alt="手繪水彩窗景與台灣都會野鳥安全飛過 5×5cm 防撞點"
              class="illustrated-hero-img"
            />
          </div>

          <div v-else class="window-frame">
            <div class="window-glass">
              <!-- 真實攝影：陽光樹葉與金背鳩（模擬窗戶映出的真實自然景致） -->
              <div
                class="glass-photo-reflection"
                :style="{ backgroundImage: `url(${assetPath('images/photos/bg-foliage-dove.webp')})` }"
              ></div>
              <div class="sunbeam"></div>
              <!-- 5x5cm 白色防撞圓點陣列 -->
              <div class="anti-collision-dots" aria-hidden="true"></div>
              <!-- 玻璃木框分格線 -->
              <div class="mullion-v"></div>
              <div class="mullion-h"></div>
            </div>

            <!-- 原圖裁切之高解析手繪鳥插畫 -->
            <img
              :src="assetPath('images/bird-magpie.png')"
              alt="飛翔的台灣藍鵲插畫"
              class="hero-bird-magpie"
            />
            <img
              :src="assetPath('images/bird-barbet.png')"
              alt="五色鳥插畫"
              class="hero-bird-barbet"
            />
          </div>
          <figcaption :class="['window-caption', { 'centered-cap': theme === 'illustrated' }]">
            5×5 cm 外側防撞點陣｜大幅降低撞窗風險
          </figcaption>
        </figure>
      </div>
    </div>

    <!-- 【起】為什麼我們發起這場行動？ -->
    <div id="origin" class="editorial-container origin-block">
      <div class="hairline-divider"></div>
      <div class="origin-grid">
        <div class="origin-heading">
          <span class="section-kicker">Chapter 01 · 起</span>
          <h2 class="section-title">看不見的隱形高牆</h2>
          <p class="origin-sub">
            窗殺（Bird-Window Collision）是都會野鳥主要的人為致死原因之一，卻往往最容易被忽略。
          </p>
        </div>

        <div class="origin-stories">
          <div class="urgency-callout">
            <div class="urgency-num font-serif tabular-nums">{{ summary.hadCollisionPct }}%</div>
            <div class="urgency-text">
              <strong>每 10 處響應場域，就有 9 處曾發生窗殺。</strong>
              在 90 處通過審核的場域中，有 <strong>{{ summary.hadCollisionCount }} 處</strong>曾親眼目擊野鳥撞窗、撿拾傷亡個體，或在玻璃上發現清晰的羽毛或撞擊留下的粉狀印痕。
            </div>
          </div>

          <blockquote class="field-quote">
            <p>
              「曾經發生過一次五色鳥撞上三樓窗戶死亡、一次鳳頭蒼鷹撞窗後暈倒才飛走；這回又在廁所發現一隻撞窗的鳳頭蒼鷹幼鳥……」
            </p>
            <footer>— 申請場域真實紀錄</footer>
          </blockquote>

          <blockquote class="field-quote">
            <p>
              「本廠三樓因大面積全落地窗，緊鄰水庫周邊樹林，經常發生野鳥誤判撞擊，希望能盡快改善。」
            </p>
            <footer>— 烏山頭給水廠 現場回饋</footer>
          </blockquote>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { assetPath } from '../services/dataService';

defineProps({
  summary: {
    type: Object,
    required: true,
  },
  theme: {
    type: String,
    default: 'editorial',
  },
});
</script>

<style scoped>
.hero-section {
  position: relative;
  padding-top: 48px;
  padding-bottom: 64px;
  overflow: hidden;
}

.hero-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: 62% 38%;
  opacity: 0.22;
  pointer-events: none;
  filter: saturate(0.75);
  mask-image: linear-gradient(180deg, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.45) 68%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.45) 68%, transparent 100%);
}

.hero-watercolor-wash {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 82% 18%, rgba(139, 176, 184, 0.22) 0%, transparent 48%),
    radial-gradient(circle at 14% 72%, rgba(123, 158, 117, 0.14) 0%, transparent 46%);
  pointer-events: none;
}

.illustrated-frame {
  width: 100%;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid var(--hairline-strong);
  background-color: #FAF6EE;
  box-shadow: 0 14px 36px rgba(43, 76, 59, 0.1);
}

.illustrated-hero-img {
  width: 100%;
  height: auto;
  display: block;
}

.window-caption.centered-cap {
  padding-left: 0;
  text-align: center;
}

.hero-grid,
.origin-block {
  position: relative;
  z-index: 2;
}

.dot-corner {
  position: absolute;
  top: 0;
  left: 0;
  width: 240px;
  height: 240px;
  opacity: 0.65;
  pointer-events: none;
  mask-image: linear-gradient(135deg, black 0%, transparent 75%);
  -webkit-mask-image: linear-gradient(135deg, black 0%, transparent 75%);
}

.hero-grid {
  display: grid;
  grid-template-columns: 1.05fr 0.95fr;
  gap: 56px;
  align-items: center;
  padding-bottom: 72px;
}

.issue-badge {
  display: inline-block;
  padding: 5px 14px;
  background-color: var(--accent-terracotta);
  color: #fff;
  font-size: 0.78rem;
  font-weight: 600;
  letter-spacing: 0.12em;
  border-radius: 999px;
  margin-bottom: 22px;
}

.hero-title {
  font-size: clamp(2.5rem, 5vw, 3.8rem);
  line-height: 1.2;
  color: var(--ink-primary);
  margin-bottom: 14px;
}

.dot-eyes {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  vertical-align: middle;
  margin-right: 6px;
  transform: translateY(-4px);
}

.ring {
  width: 0.72em;
  height: 0.72em;
  border-radius: 50%;
  border: 3px solid var(--ink-primary);
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.ring span {
  width: 0.22em;
  height: 0.22em;
  border-radius: 50%;
  background-color: var(--accent-terracotta);
}

.hero-en {
  font-family: var(--font-serif);
  font-size: 1rem;
  color: var(--ink-muted);
  letter-spacing: 0.08em;
  margin-bottom: 24px;
}

.hero-desc {
  font-size: 1.02rem;
  color: var(--ink-secondary);
  line-height: 1.9;
  margin-bottom: 30px;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 36px;
}

.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  padding: 0 24px;
  background-color: var(--ink-primary);
  color: #F7F5F0;
  text-decoration: none;
  font-size: 0.92rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  border-radius: 4px;
  transition: background-color 0.2s, transform 0.2s;
}

.btn-primary:hover {
  background-color: #2A5041;
  transform: translateY(-1px);
}

.btn-ghost {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  padding: 0 22px;
  border: 1px solid var(--hairline-strong);
  color: var(--ink-primary);
  text-decoration: none;
  font-size: 0.92rem;
  font-weight: 500;
  border-radius: 4px;
  transition: background-color 0.2s;
}

.btn-ghost:hover {
  background-color: rgba(30, 58, 47, 0.06);
}

.co-organizers {
  display: flex;
  align-items: center;
  gap: 16px;
  padding-top: 20px;
  border-top: 1px solid var(--hairline);
}

.co-label {
  font-size: 0.75rem;
  letter-spacing: 0.14em;
  color: var(--ink-muted);
  white-space: nowrap;
}

.co-logos {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}

.co-logo {
  height: 30px;
  width: auto;
  object-fit: contain;
  opacity: 0.88;
}

.co-sep {
  color: var(--ink-muted);
  font-size: 0.85rem;
}

/* 右側玻璃窗與手繪鳥視覺框 */
.hero-visual {
  position: relative;
  display: flex;
  justify-content: center;
}

.visual-figure {
  margin: 0;
  width: 100%;
  max-width: 470px;
}

.window-frame {
  position: relative;
  width: 100%;
  aspect-ratio: 4 / 4.4;
  padding: 16px;
  background-color: #EAE5D9;
  border: 1px solid var(--hairline-strong);
  box-shadow: var(--shadow-soft);
}

.window-glass {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
  border: 1px solid rgba(30, 58, 47, 0.22);
  background: linear-gradient(155deg, #A9C8D3 0%, #D3E3E4 42%, #8FB295 100%);
}

.glass-photo-reflection {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center;
  transform: scale(1.04);
  filter: contrast(1.02) brightness(1.04);
}

.sunbeam {
  position: absolute;
  inset: 0;
  background: linear-gradient(125deg, rgba(255, 255, 255, 0.34) 0%, rgba(255, 255, 255, 0.04) 45%, transparent 65%);
}

/* 5x5 cm 白色圓點陣列 */
.anti-collision-dots {
  position: absolute;
  inset: 14% 12%;
  background-image: radial-gradient(rgba(255, 255, 255, 0.94) 4.2px, transparent 4.8px);
  background-size: 32px 32px;
  filter: drop-shadow(0 1px 2px rgba(30, 58, 47, 0.22));
}

.mullion-v {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 34%;
  width: 8px;
  background: linear-gradient(90deg, #EDEAE0, #D9D3C5);
  border-left: 1px solid rgba(30, 58, 47, 0.14);
  border-right: 1px solid rgba(30, 58, 47, 0.14);
}

.mullion-h {
  position: absolute;
  left: 0;
  right: 0;
  top: 28%;
  height: 8px;
  background: linear-gradient(180deg, #EDEAE0, #D9D3C5);
  border-top: 1px solid rgba(30, 58, 47, 0.14);
  border-bottom: 1px solid rgba(30, 58, 47, 0.14);
}

.window-caption {
  margin-top: 14px;
  padding-left: 72px;
  text-align: right;
  color: var(--ink-muted);
  font-size: 0.78rem;
  font-weight: 500;
  letter-spacing: 0.05em;
}

.hero-bird-magpie {
  position: absolute;
  top: -26px;
  right: -28px;
  width: 155px;
  height: auto;
  filter: drop-shadow(0 8px 16px rgba(30, 58, 47, 0.15));
  pointer-events: none;
  animation: gentleFloat 6s ease-in-out infinite;
}

.hero-bird-barbet {
  position: absolute;
  bottom: -22px;
  left: -30px;
  width: 108px;
  height: auto;
  filter: drop-shadow(0 6px 14px rgba(30, 58, 47, 0.16));
  pointer-events: none;
}

@keyframes gentleFloat {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-7px) rotate(-1.5deg); }
}

/* Chapter 01 Origin 區塊 */
.origin-block {
  padding-top: 12px;
}

.origin-grid {
  display: grid;
  grid-template-columns: 0.85fr 1.15fr;
  gap: 52px;
  padding-top: 56px;
  align-items: start;
}

.origin-sub {
  color: var(--ink-secondary);
  font-size: 0.98rem;
  line-height: 1.85;
}

.origin-stories {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.urgency-callout {
  display: flex;
  align-items: center;
  gap: 24px;
  padding: 24px 28px;
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline);
  border-left: 4px solid var(--accent-terracotta);
}

.urgency-num {
  font-size: 2.6rem;
  color: var(--accent-terracotta);
  line-height: 1;
  white-space: nowrap;
}

.urgency-text {
  font-size: 0.94rem;
  color: var(--ink-secondary);
  line-height: 1.75;
}

.urgency-text strong {
  color: var(--ink-primary);
}

.field-quote {
  margin: 0;
  padding: 18px 22px;
  background-color: rgba(255, 255, 255, 0.65);
  border-left: 2px solid var(--ink-primary);
}

.field-quote p {
  font-family: var(--font-serif);
  font-size: 0.98rem;
  color: var(--ink-primary);
  line-height: 1.8;
  margin-bottom: 8px;
}

.field-quote footer {
  font-size: 0.8rem;
  color: var(--ink-muted);
  letter-spacing: 0.04em;
}

@media (max-width: 900px) {
  .hero-grid {
    grid-template-columns: 1fr;
    gap: 44px;
    padding-bottom: 48px;
  }
  .hero-visual {
    order: -1;
  }
  .visual-figure {
    max-width: 360px;
  }
  .window-frame {
    aspect-ratio: 4 / 3.6;
  }
  .window-caption {
    padding-left: 62px;
    font-size: 0.74rem;
  }
  .hero-bird-magpie {
    width: 112px;
    top: -16px;
    right: -12px;
  }
  .hero-bird-barbet {
    width: 82px;
    bottom: -14px;
    left: -12px;
  }
  .origin-grid {
    grid-template-columns: 1fr;
    gap: 28px;
    padding-top: 40px;
  }
  .urgency-callout {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
    padding: 20px;
  }
}
</style>
