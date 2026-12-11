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
          <p class="section-lead">
            精選全台 <strong>{{ cases.length }} 處</strong>已回傳且同意公開之真實改造案例。左側為改造前反光或透明玻璃，右側為張貼 5×5 cm 友善窗貼後之實拍（點擊照片可放大檢視細節）。
          </p>
        </div>

        <div v-if="cases.length" class="ba-nav-controls">
          <span class="ba-counter tabular-nums">
            {{ String(activeIndex + 1).padStart(2, '0') }} / {{ String(cases.length).padStart(2, '0') }}
          </span>
          <button type="button" class="nav-arrow" aria-label="上一組案例" @click="prevCase">←</button>
          <button type="button" class="nav-arrow" aria-label="下一組案例" @click="nextCase">→</button>
        </div>
      </div>

      <!-- 12 處場域快選膠囊列（嚴格依使用者選擇之公開程度呈現） -->
      <div
        v-if="cases.length"
        ref="selectorRef"
        class="case-selector no-scrollbar"
        role="tablist"
        aria-label="改造實景案例切換"
      >
        <button
          v-for="(item, idx) in cases"
          :key="item.id"
          :ref="(el) => setChipRef(el, idx)"
          type="button"
          role="tab"
          :aria-selected="activeIndex === idx"
          :class="['case-chip', { active: activeIndex === idx }]"
          @click="activeIndex = idx"
        >
          <span class="chip-idx tabular-nums">{{ String(idx + 1).padStart(2, '0') }}</span>
          <span>{{ item.location }}</span>
        </button>
      </div>

      <!-- 主對比展示框：左前・右後 -->
      <div v-if="currentCase" class="ba-showcase">
        <div class="showcase-top">
          <div class="showcase-title-group">
            <h3 class="font-serif showcase-location">{{ currentCase.location }}</h3>
            <span class="showcase-spot">張貼位置：{{ currentCase.spot }}</span>
          </div>
          <span v-if="currentCase.credit" class="showcase-credit">{{ currentCase.credit }}</span>
        </div>

        <div class="pair-grid">
          <!-- 左側：Before -->
          <figure class="photo-card" @click="openLightbox(currentCase.beforeImg, `${currentCase.location} — BEFORE｜改造前`)">
            <div class="photo-frame">
              <img
                :src="assetPath(currentCase.beforeImg)"
                :alt="`${currentCase.location} 改造前照片`"
                loading="lazy"
              />
              <span class="photo-tag tag-before">BEFORE｜改造前</span>
              <span class="zoom-hint">🔍 放大</span>
            </div>
          </figure>

          <!-- 中間過場箭頭 -->
          <div class="pair-arrow" aria-hidden="true">→</div>

          <!-- 右側：After / 遠景 -->
          <figure class="photo-card" @click="openLightbox(currentCase.afterImg, `${currentCase.location} — ${currentCase.afterLabel}`)">
            <div class="photo-frame">
              <img
                :src="assetPath(currentCase.afterImg)"
                :alt="`${currentCase.location} 改造後照片`"
                loading="lazy"
              />
              <span class="photo-tag tag-after">{{ currentCase.afterLabel }}</span>
              <span class="zoom-hint">🔍 放大</span>
            </div>
          </figure>
        </div>

        <!-- 申請者回饋心得（若有） -->
        <blockquote v-if="currentCase.quote" class="case-quote">
          <p>{{ currentCase.quote }}</p>
        </blockquote>

        <div class="showcase-footer">
          <span class="privacy-caption">※ 場域名稱皆依回報表單之公開意願（完整場域／行政區／縣市）呈現，僅收錄同意公開照片之場域。</span>
          <div class="mobile-pager">
            <button type="button" class="pager-btn" @click="prevCase">← 上一組</button>
            <button type="button" class="pager-btn" @click="nextCase">下一組 →</button>
          </div>
        </div>
      </div>
    </div>

    <!-- 點擊放大燈箱（完整原比例檢視） -->
    <transition name="lb-fade">
      <div v-if="lightboxImg" class="lb-backdrop" @click.self="closeLightbox">
        <div class="lb-dialog">
          <div class="lb-header">
            <span class="lb-title">{{ lightboxCaption }}</span>
            <button type="button" class="lb-close" aria-label="關閉大圖" @click="closeLightbox">✕</button>
          </div>
          <div class="lb-img-wrap">
            <img :src="assetPath(lightboxImg)" :alt="lightboxCaption" />
          </div>
        </div>
      </div>
    </transition>
  </section>
</template>

<script setup>
import { ref, computed, watch, nextTick, onMounted } from 'vue';
import { assetPath, fetchGalleryData } from '../services/dataService';

const cases = ref([]);
const activeIndex = ref(0);
const lightboxImg = ref('');
const lightboxCaption = ref('');
const selectorRef = ref(null);
const chipRefs = ref([]);

const setChipRef = (el, idx) => {
  if (el) chipRefs.value[idx] = el;
};

const scrollActiveChipIntoView = async () => {
  await nextTick();
  const container = selectorRef.value;
  const chip = chipRefs.value[activeIndex.value];
  if (!container || !chip) return;

  const targetLeft = chip.offsetLeft - container.clientWidth / 2 + chip.clientWidth / 2;
  container.scrollTo({
    left: Math.max(0, targetLeft),
    behavior: 'smooth',
  });
};

watch(activeIndex, () => {
  scrollActiveChipIntoView();
});

const currentCase = computed(() => cases.value[activeIndex.value] || null);

const prevCase = () => {
  if (!cases.value.length) return;
  activeIndex.value = (activeIndex.value - 1 + cases.value.length) % cases.value.length;
};

const nextCase = () => {
  if (!cases.value.length) return;
  activeIndex.value = (activeIndex.value + 1) % cases.value.length;
};

const openLightbox = (imgPath, caption) => {
  lightboxImg.value = imgPath;
  lightboxCaption.value = caption;
};

const closeLightbox = () => {
  lightboxImg.value = '';
  lightboxCaption.value = '';
};

onMounted(async () => {
  try {
    cases.value = await fetchGalleryData();
  } catch (err) {
    console.error('Failed to load gallery data:', err);
  }
});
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
  opacity: 0.14;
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
  gap: 20px;
  flex-wrap: wrap;
  margin-bottom: 24px;
}

.ba-nav-controls {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.ba-counter {
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--ink-muted);
  margin-right: 4px;
}

.nav-arrow {
  width: 42px;
  height: 42px;
  border: 1px solid var(--hairline-strong);
  background-color: var(--bg-surface);
  color: var(--ink-primary);
  border-radius: 50%;
  font-size: 1rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
}

.nav-arrow:hover {
  background-color: var(--ink-primary);
  border-color: var(--ink-primary);
  color: #F7F5F0;
}

/* 12 處場域快選列 */
.case-selector {
  display: flex;
  align-items: center;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 10px;
  margin-bottom: 14px;
  -webkit-overflow-scrolling: touch;
}

.case-chip {
  flex-shrink: 0;
  min-height: 38px;
  padding: 6px 14px;
  background-color: rgba(255, 255, 255, 0.82);
  border: 1px solid var(--hairline);
  border-radius: 999px;
  color: var(--ink-secondary);
  font-size: 0.82rem;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  transition: all 0.2s ease;
}

.case-chip:hover {
  border-color: var(--ink-primary);
  color: var(--ink-primary);
}

.case-chip.active {
  background-color: var(--ink-primary);
  border-color: var(--ink-primary);
  color: #F7F5F0;
}

.chip-idx {
  font-size: 0.7rem;
  opacity: 0.72;
}

/* 主展示卡片 */
.ba-showcase {
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline-strong);
  box-shadow: var(--shadow-card);
  padding: 26px 28px 22px;
}

.showcase-top {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 18px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--hairline);
}

.showcase-title-group {
  display: flex;
  align-items: baseline;
  gap: 12px;
  flex-wrap: wrap;
}

.showcase-location {
  font-size: 1.32rem;
  color: var(--ink-primary);
}

.showcase-spot {
  font-size: 0.86rem;
  color: var(--ink-muted);
}

.showcase-credit {
  font-size: 0.76rem;
  color: var(--ink-secondary);
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline);
  padding: 3px 10px;
  border-radius: 999px;
}

/* 左前・右後並排格線 */
.pair-grid {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 18px;
  align-items: center;
}

.photo-card {
  margin: 0;
  cursor: zoom-in;
}

.photo-frame {
  position: relative;
  width: 100%;
  aspect-ratio: 4 / 3;
  overflow: hidden;
  background-color: #E8E4DA;
  border: 1px solid var(--hairline);
}

.photo-frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.35s ease;
}

.photo-card:hover .photo-frame img {
  transform: scale(1.03);
}

.photo-tag {
  position: absolute;
  top: 12px;
  left: 12px;
  padding: 4px 11px;
  font-size: 0.74rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  border-radius: 2px;
  backdrop-filter: blur(6px);
}

.tag-before {
  background-color: rgba(30, 58, 47, 0.82);
  color: #F7F5F0;
}

.tag-after {
  background-color: rgba(200, 125, 85, 0.92);
  color: #FFFFFF;
}

.zoom-hint {
  position: absolute;
  right: 10px;
  bottom: 10px;
  padding: 3px 9px;
  background-color: rgba(247, 245, 240, 0.88);
  color: var(--ink-primary);
  font-size: 0.72rem;
  font-weight: 600;
  border-radius: 999px;
  opacity: 0.85;
}

.pair-arrow {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline-strong);
  color: var(--accent-terracotta);
  font-size: 1.1rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.case-quote {
  margin: 18px 0 0;
  padding: 14px 18px;
  background-color: var(--bg-paper);
  border-left: 3px solid var(--accent-terracotta);
  font-family: var(--font-serif);
  font-size: 0.92rem;
  color: var(--ink-primary);
  line-height: 1.75;
}

.showcase-footer {
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px solid var(--hairline);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
}

.privacy-caption {
  font-size: 0.76rem;
  color: var(--ink-muted);
}

.mobile-pager {
  display: none;
  gap: 10px;
}

.pager-btn {
  min-height: 40px;
  padding: 0 16px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline-strong);
  border-radius: 4px;
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--ink-primary);
}

/* 燈箱 */
.lb-backdrop {
  position: fixed;
  inset: 0;
  z-index: 120;
  background-color: rgba(18, 30, 24, 0.86);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
}

.lb-dialog {
  max-width: 960px;
  width: 100%;
  max-height: 92vh;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline-strong);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.lb-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 18px;
  border-bottom: 1px solid var(--hairline);
}

.lb-title {
  font-family: var(--font-serif);
  font-size: 0.96rem;
  font-weight: 700;
  color: var(--ink-primary);
}

.lb-close {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: 1px solid var(--hairline-strong);
  background-color: var(--bg-surface);
  color: var(--ink-primary);
}

.lb-img-wrap {
  padding: 12px;
  background-color: #16201C;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: auto;
}

.lb-img-wrap img {
  max-width: 100%;
  max-height: 78vh;
  object-fit: contain;
}

.lb-fade-enter-active,
.lb-fade-leave-active {
  transition: opacity 0.2s ease;
}
.lb-fade-enter-from,
.lb-fade-leave-to {
  opacity: 0;
}

@media (max-width: 780px) {
  .ba-showcase {
    padding: 18px 16px;
  }
  .pair-grid {
    grid-template-columns: 1fr;
    gap: 10px;
  }
  .pair-arrow {
    margin: 0 auto;
    transform: rotate(90deg);
    width: 32px;
    height: 32px;
    font-size: 0.95rem;
  }
  .mobile-pager {
    display: flex;
    width: 100%;
    justify-content: space-between;
  }
}
</style>
