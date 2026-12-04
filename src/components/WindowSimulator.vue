<template>
  <section id="science" class="editorial-section alt-bg">
    <div class="editorial-container">
      <div class="sim-header">
        <span class="section-kicker">Chapter 02 · 承｜從迷思到科學</span>
        <h2 class="section-title">貼在「內側」還是「外側」？親眼看看野鳥的視角</h2>
        <p class="section-lead">
          在本次 90 位關心生態的申請者前測中，有高達
          <strong>{{ summary.quizStats.q3WrongSidePct }}%（{{ summary.quizStats.q3InsidePct }}% 選內側、{{ summary.quizStats.q3BothPct }}% 認為兩側皆可）</strong>
          一開始答錯了施作位置。切換下方按鈕，模擬戶外強光下玻璃反射的真實差異：
        </p>
      </div>

      <div class="sim-card">
        <!-- 控制切換列 -->
        <div class="sim-controls" role="tablist" aria-label="玻璃施作位置模擬">
          <button
            v-for="m in modes"
            :key="m.id"
            type="button"
            role="tab"
            :aria-selected="activeMode === m.id"
            :class="['sim-tab', { active: activeMode === m.id, safe: m.id === 'outside' && activeMode === m.id }]"
            @click="activeMode = m.id"
          >
            <span class="tab-badge">{{ m.badge }}</span>
            <span class="tab-label">{{ m.label }}</span>
          </button>
        </div>

        <!-- 光學模擬畫布 -->
        <div class="sim-stage-grid">
          <div class="sim-viewport" :class="`mode-${activeMode}`">
            <!-- 1. 室內暗背景 -->
            <div class="sim-room-bg"></div>

            <!-- 2. 貼在內側時的點點層（會被外層強烈樹影反光吃掉！） -->
            <div v-if="activeMode === 'inside'" class="dots-layer dots-inside"></div>

            <!-- 3. 玻璃外層的強烈天空與樹影反射（使用真實攝影樹林與金背鳩） -->
            <div class="reflection-layer">
              <div
                class="ref-photo"
                :style="{ backgroundImage: `url(${assetPath('images/photos/bg-foliage-dove.webp')})` }"
              ></div>
              <div class="ref-tint"></div>
              <div class="ref-sheen"></div>
            </div>

            <!-- 4. 貼在外側時的點點層（位於反射最表層，清晰打破鏡面！） -->
            <div v-if="activeMode === 'outside'" class="dots-layer dots-outside"></div>

            <!-- 模擬小鳥反應 -->
            <div class="bird-indicator" :class="`bird-${activeMode}`">
              <img :src="assetPath('images/bird-dove.png')" alt="模擬飛行野鳥" />
              <span class="bird-bubble">{{ currentModeObj.birdThought }}</span>
            </div>

            <div class="viewport-tag">{{ currentModeObj.tag }}</div>
          </div>

          <!-- 右側即時科學解析 -->
          <div class="sim-explain">
            <div :class="['status-pill', currentModeObj.statusClass]">
              {{ currentModeObj.statusText }}
            </div>
            <h3 class="font-serif explain-title">{{ currentModeObj.title }}</h3>
            <p class="explain-body">{{ currentModeObj.desc }}</p>

            <div class="golden-rule-box">
              <div class="rule-title">國際防鳥撞 5×5 cm 設計準則</div>
              <ul class="rule-list">
                <li><strong>間距 5×5 公分（2"×2"）</strong>：空隙小到鳥類判斷「鑽不過去」，因而主動閃避。</li>
                <li><strong>圓點直徑 ≥ 6 mm</strong>：確保飛行高速下依然清晰可辨。</li>
                <li><strong>優先貼於「玻璃外側」</strong>：直接打破表層反光，依據國際防鳥撞準則（American Bird Conservancy）可預防 <strong>90% 以上</strong>窗殺事件。</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, computed } from 'vue';
import { assetPath } from '../services/dataService';

defineProps({
  summary: {
    type: Object,
    required: true,
  },
});

const activeMode = ref('inside');

const modes = [
  {
    id: 'none',
    badge: '危險',
    label: '無任何防護',
    tag: '鳥類視角：宛如整片無阻礙的藍天與樹林',
    statusClass: 'danger',
    statusText: '⚠️ 高風險：極易發生高速撞擊',
    title: '完美的鏡面，致命的幻覺',
    desc: '在戶外日照下，玻璃表面會像鏡子一樣清晰倒映出天空與綠樹。野鳥無法理解「玻璃」的概念，會直接加速朝倒影中的樹林飛去。',
    birdThought: '前面有樹林可以飛過去！',
  },
  {
    id: 'inside',
    badge: '常見誤區',
    label: '貼在玻璃內側',
    tag: '鳥類視角：反光覆蓋內側白點，幾乎看不見',
    statusClass: 'warn',
    statusText: '⚠️ 防護力大打折扣（最常見失誤）',
    title: '貼在裡面，反光還是會把點點吃掉',
    desc: '許多人擔心風吹日曬而將窗貼貼在室內側。但當室外光線強於室內時，玻璃表層的鏡面反射會直接蓋過內側圖案，從外面看依然像一片天空。',
    birdThought: '好像有東西？但樹影太亮看不清…',
  },
  {
    id: 'outside',
    badge: '正確做法',
    label: '貼在玻璃外側',
    tag: '鳥類視角：清晰看見 5×5cm 白色點陣，安全繞飛',
    statusClass: 'safe',
    statusText: '✅ 有效預防 90% 以上窗殺事件',
    title: '貼在外側，徹底打破致命鏡面！',
    desc: '將 5×5 公分間距的白色圓點貼在與室外空氣接觸的那一面，能直接截斷玻璃表層的藍天與樹影倒影，讓飛過的野鳥在遠處就能看見障礙物、優雅轉彎。',
    birdThought: '前面有障礙物，快繞過去！',
  },
];

const currentModeObj = computed(() => modes.find((m) => m.id === activeMode.value) || modes[1]);
</script>

<style scoped>
.sim-header {
  margin-bottom: 32px;
}

.sim-card {
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline);
  box-shadow: var(--shadow-card);
  padding: 28px;
}

.sim-controls {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-bottom: 24px;
}

.sim-tab {
  min-height: 54px;
  padding: 10px 14px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 3px;
  transition: all 0.2s ease;
  color: var(--ink-secondary);
}

.sim-tab:hover {
  border-color: var(--ink-primary);
}

.sim-tab.active {
  background-color: var(--ink-primary);
  border-color: var(--ink-primary);
  color: #F7F5F0;
}

.sim-tab.active.safe {
  background-color: #255943;
  border-color: #255943;
}

.tab-badge {
  font-size: 0.7rem;
  letter-spacing: 0.06em;
  opacity: 0.82;
}

.tab-label {
  font-size: 0.94rem;
  font-weight: 600;
}

.sim-stage-grid {
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 32px;
  align-items: center;
}

.sim-viewport {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 11;
  border: 6px solid #DCD6C8;
  overflow: hidden;
  background-color: #1A2421;
}

.sim-room-bg {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, #1E2825 0%, #2A3531 100%);
}

.reflection-layer {
  position: absolute;
  inset: 0;
  transition: opacity 0.4s ease;
  opacity: 0.92;
}

.ref-photo {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center;
  transform: scale(1.03);
}

.ref-tint {
  position: absolute;
  inset: 0;
  background: linear-gradient(155deg, rgba(134, 179, 199, 0.24) 0%, rgba(203, 224, 230, 0.12) 50%, rgba(34, 78, 52, 0.22) 100%);
}

.ref-sheen {
  position: absolute;
  inset: 0;
  background: linear-gradient(122deg, rgba(255, 255, 255, 0.48) 0%, rgba(255, 255, 255, 0.08) 42%, transparent 56%);
}

.dots-layer {
  position: absolute;
  inset: 0;
  background-image: radial-gradient(rgba(255, 255, 255, 0.96) 4.2px, transparent 4.8px);
  background-size: 30px 30px;
  transition: opacity 0.35s ease;
}

/* 貼在內側：隱約透出在反光下，看得出有貼但霧糊不明顯 */
.dots-inside {
  z-index: 2;
  opacity: 0.34;
  filter: blur(0.9px);
}

/* 貼在外側：位於反光層上方，非常清晰 */
.dots-outside {
  z-index: 3;
  opacity: 0.96;
  filter: drop-shadow(0 1px 2px rgba(20, 40, 30, 0.35));
}

.bird-indicator {
  position: absolute;
  z-index: 5;
  display: flex;
  flex-direction: column;
  align-items: center;
  transition: all 0.55s cubic-bezier(0.22, 1, 0.36, 1);
}

.bird-indicator img {
  width: 82px;
  height: auto;
  filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.25));
}

.bird-none {
  top: 42%;
  left: 44%;
  transform: scale(1.08);
}

.bird-inside {
  top: 38%;
  left: 38%;
  transform: scale(1.02) rotate(-3deg);
}

.bird-outside {
  top: 18%;
  left: 10%;
  transform: scale(0.92) rotate(-14deg);
}

.bird-bubble {
  margin-top: 4px;
  padding: 4px 10px;
  background-color: rgba(255, 255, 255, 0.94);
  color: var(--ink-primary);
  font-size: 0.74rem;
  font-weight: 600;
  border-radius: 999px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.14);
  white-space: nowrap;
}

.viewport-tag {
  position: absolute;
  z-index: 6;
  left: 0;
  right: 0;
  bottom: 0;
  padding: 8px 14px;
  background: rgba(24, 42, 34, 0.82);
  color: #F7F5F0;
  font-size: 0.78rem;
  letter-spacing: 0.03em;
}

.status-pill {
  display: inline-block;
  padding: 4px 12px;
  font-size: 0.8rem;
  font-weight: 600;
  border-radius: 999px;
  margin-bottom: 12px;
}

.status-pill.danger {
  background-color: #FDECE8;
  color: #B23A24;
}

.status-pill.warn {
  background-color: #FDF3E1;
  color: #9E5E12;
}

.status-pill.safe {
  background-color: #E5F3EC;
  color: #1D6142;
}

.explain-title {
  font-size: 1.38rem;
  color: var(--ink-primary);
  margin-bottom: 10px;
}

.explain-body {
  font-size: 0.94rem;
  color: var(--ink-secondary);
  line-height: 1.8;
  margin-bottom: 20px;
}

.golden-rule-box {
  padding: 16px 18px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline);
}

.rule-title {
  font-size: 0.82rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--ink-primary);
  margin-bottom: 8px;
}

.rule-list {
  margin: 0;
  padding-left: 18px;
  font-size: 0.86rem;
  color: var(--ink-secondary);
  line-height: 1.75;
}

.rule-list li {
  margin-bottom: 4px;
}

@media (max-width: 860px) {
  .sim-card {
    padding: 18px;
  }
  .sim-controls {
    grid-template-columns: 1fr;
    gap: 8px;
  }
  .sim-tab {
    flex-direction: row;
    justify-content: space-between;
    min-height: 46px;
    padding: 8px 14px;
  }
  .sim-stage-grid {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  .bird-indicator img {
    width: 64px;
  }
}
</style>
