<template>
  <section id="diy" class="editorial-section alt-bg diy-section">
    <div
      class="diy-photo-bg"
      :style="{ backgroundImage: `url(${assetPath('images/photos/bg-whiteeye-tree.webp')})` }"
      aria-hidden="true"
    ></div>
    <div class="editorial-container diy-inner">
      <div class="diy-head">
        <span class="section-kicker">Chapter 04 · 合｜九十個起點，下一扇窗由你接力</span>
        <h2 class="section-title">錯過窗貼申請？你也能在家輕鬆 DIY</h2>
        <p class="section-lead">
          只要掌握 <strong>5×5 公分間距</strong> 與 <strong>貼於玻璃外側</strong> 兩大原則，用文具店常見的戶外圓點貼紙、白色油漆筆或垂掛防撞繩，就能親手守護飛過家門前的野鳥。
        </p>
      </div>

      <div class="diy-grid">
        <!-- 左欄：5x5cm 窗戶貼紙與防撞繩估算器 -->
        <div class="calc-card">
          <div class="calc-kicker">📏 居家防窗殺微型估算器</div>
          <h3 class="font-serif calc-title">算算看，我家的窗戶需要幾顆圓點？</h3>

          <div class="slider-group">
            <div class="slider-label">
              <span>窗戶寬度</span>
              <strong class="tabular-nums">{{ widthCm }} cm</strong>
            </div>
            <input
              v-model.number="widthCm"
              type="range"
              min="40"
              max="300"
              step="10"
              class="editorial-slider"
              aria-label="窗戶寬度（公分）"
            />
          </div>

          <div class="slider-group">
            <div class="slider-label">
              <span>窗戶高度</span>
              <strong class="tabular-nums">{{ heightCm }} cm</strong>
            </div>
            <input
              v-model.number="heightCm"
              type="range"
              min="40"
              max="260"
              step="10"
              class="editorial-slider"
              aria-label="窗戶高度（公分）"
            />
          </div>

          <!-- 即時計算結果 -->
          <div class="calc-results">
            <div class="res-box">
              <div class="res-label">5×5 cm 點點貼方案</div>
              <div class="res-val font-serif tabular-nums">{{ estimatedDots }}<span> 顆</span></div>
              <div class="res-hint">約 {{ dotPacks }} 張市售 8mm 圓點貼紙（每張約 150 顆）</div>
            </div>

            <div class="res-box">
              <div class="res-label">垂直防撞繩方案</div>
              <div class="res-val font-serif tabular-nums">{{ estimatedStrings }}<span> 條</span></div>
              <div class="res-hint">每隔 10 cm 垂掛一條直徑 ≥ 3mm 傘繩或棉繩</div>
            </div>
          </div>

          <p class="calc-tip">
            💡 <strong>小秘訣</strong>：補點推薦使用<strong>白色油漆筆或戶外用圓點貼紙</strong>最持久；若使用<strong>擦擦筆</strong>，因墨水遇高溫日曬會變透明，僅建議用於短期測試或陰面窗戶。窗貼邊緣若翹起，可用透明膠帶封邊固定！
          </p>
        </div>

        <!-- 右欄：原圖「窗貼使用 5 步驟」精煉圖解 -->
        <div class="steps-card">
          <div class="steps-header">
            <h3 class="font-serif steps-title">靜電窗貼施作 5 步驟</h3>
            <img :src="assetPath('images/bird-barbet.png')" alt="五色鳥" class="steps-bird" />
          </div>

          <ol class="step-list">
            <li>
              <span class="step-idx">01</span>
              <div>
                <strong>清潔玻璃外側（可微噴清水）</strong>
                <p>仔細擦拭窗戶外側，移除灰塵與油汙；亦可於玻璃表面微噴一點清水，幫助後續對位與貼平。</p>
              </div>
            </li>
            <li>
              <span class="step-idx">02</span>
              <div>
                <strong>從角落撕下底紙</strong>
                <p>由一角緩慢撕開底紙，切勿一口氣全部撕開以免沾黏。</p>
              </div>
            </li>
            <li>
              <span class="step-idx">03</span>
              <div>
                <strong>對齊上緣、由上往下貼平</strong>
                <p>對準窗框上緣與邊角後，由上往下緩慢將靜電貼平整覆上。</p>
              </div>
            </li>
            <li>
              <span class="step-idx">04</span>
              <div>
                <strong>輕推排氣</strong>
                <p>使用乾布、刮刀或直尺由中心向外輕推，排除氣泡與多餘水氣。</p>
              </div>
            </li>
            <li>
              <span class="step-idx">05</span>
              <div>
                <strong>避免重複撕貼</strong>
                <p>貼上後避免反覆拉扯重貼，以免降低靜電附著力。</p>
              </div>
            </li>
          </ol>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, computed } from 'vue';
import { assetPath } from '../services/dataService';

const widthCm = ref(120);
const heightCm = ref(150);

const estimatedDots = computed(() => {
  const cols = Math.max(1, Math.floor(widthCm.value / 5));
  const rows = Math.max(1, Math.floor(heightCm.value / 5));
  return cols * rows;
});

const dotPacks = computed(() => Math.max(1, Math.ceil(estimatedDots.value / 150)));

const estimatedStrings = computed(() => Math.max(2, Math.floor(widthCm.value / 10) + 1));
</script>

<style scoped>
.diy-section {
  position: relative;
  overflow: hidden;
}

.diy-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center;
  opacity: 0.13;
  pointer-events: none;
  filter: saturate(0.75);
  mask-image: linear-gradient(180deg, transparent 0%, black 18%, black 82%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, black 18%, black 82%, transparent 100%);
}

.diy-inner {
  position: relative;
  z-index: 2;
}

.diy-head {
  margin-bottom: 32px;
}

.diy-grid {
  display: grid;
  grid-template-columns: 1.05fr 0.95fr;
  gap: 28px;
  align-items: stretch;
}

.calc-card,
.steps-card {
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline);
  padding: 28px;
}

.calc-kicker {
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--accent-terracotta);
  margin-bottom: 8px;
}

.calc-title,
.steps-title {
  font-size: 1.32rem;
  color: var(--ink-primary);
  margin-bottom: 22px;
}

.slider-group {
  margin-bottom: 18px;
}

.slider-label {
  display: flex;
  justify-content: space-between;
  font-size: 0.9rem;
  color: var(--ink-secondary);
  margin-bottom: 8px;
}

.slider-label strong {
  color: var(--ink-primary);
  font-size: 1rem;
}

.editorial-slider {
  width: 100%;
  height: 6px;
  accent-color: var(--ink-primary);
  cursor: pointer;
}

.calc-results {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 14px;
  margin: 24px 0 18px;
}

.res-box {
  padding: 16px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline);
}

.res-label {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--ink-muted);
  margin-bottom: 6px;
}

.res-val {
  font-size: 2rem;
  color: var(--ink-primary);
  line-height: 1.1;
  margin-bottom: 6px;
}

.res-val span {
  font-size: 0.85rem;
  font-family: var(--font-sans);
  font-weight: 500;
}

.res-hint {
  font-size: 0.76rem;
  color: var(--ink-secondary);
  line-height: 1.5;
}

.calc-tip {
  font-size: 0.84rem;
  color: var(--ink-secondary);
  line-height: 1.7;
  padding-top: 14px;
  border-top: 1px solid var(--hairline);
}

.steps-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.steps-header .steps-title {
  margin-bottom: 0;
}

.steps-bird {
  width: 52px;
  height: auto;
}

.step-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.step-list li {
  display: flex;
  gap: 14px;
  align-items: flex-start;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--hairline);
}

.step-list li:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.step-idx {
  font-family: var(--font-serif);
  font-size: 0.92rem;
  font-weight: 700;
  color: var(--accent-terracotta);
  padding-top: 2px;
}

.step-list strong {
  display: block;
  font-size: 0.94rem;
  color: var(--ink-primary);
  margin-bottom: 2px;
}

.step-list p {
  font-size: 0.84rem;
  color: var(--ink-secondary);
  line-height: 1.6;
}

@media (max-width: 860px) {
  .diy-grid {
    grid-template-columns: 1fr;
  }
  .calc-card,
  .steps-card {
    padding: 20px;
  }
  .calc-results {
    grid-template-columns: 1fr;
  }
}
</style>
