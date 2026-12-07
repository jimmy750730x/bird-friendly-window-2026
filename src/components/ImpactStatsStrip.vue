<template>
  <section class="stats-strip-section">
    <div
      v-if="theme !== 'illustrated'"
      class="stats-photo-bg"
      :style="{ backgroundImage: `url(${assetPath('images/photos/bg-barbet-flight-1.webp')})` }"
      aria-hidden="true"
    ></div>
    <div class="editorial-container stats-inner">
      <div class="stats-header">
        <div v-if="theme === 'illustrated'" class="botanical-divider" aria-hidden="true">
          <span class="div-line"></span>
          <svg class="leaf-svg" viewBox="0 0 120 20" fill="none">
            <path d="M10 10C30 10 45 4 60 10C75 16 90 10 110 10" stroke="#7B9E75" stroke-width="1.2" />
            <ellipse cx="42" cy="7" rx="7" ry="3.2" transform="rotate(-18 42 7)" fill="#7B9E75" fill-opacity="0.55" />
            <ellipse cx="60" cy="10" rx="5.5" ry="3" fill="#C98556" fill-opacity="0.65" />
            <ellipse cx="78" cy="13" rx="7" ry="3.2" transform="rotate(18 78 13)" fill="#7B9E75" fill-opacity="0.55" />
          </svg>
          <span class="div-line"></span>
        </div>
        <span class="stats-eyebrow">2026 行動成果總覽 · 已排除重複申請之有效數據</span>
      </div>

      <div class="stats-grid">
        <div class="stat-cell">
          <img v-if="theme === 'illustrated'" :src="assetPath('images/bird-barbet.png')" alt="" class="stat-bird-icon" />
          <div class="stat-num font-serif tabular-nums">{{ summary.totalApplications }}</div>
          <div class="stat-unit">處響應場域</div>
          <div class="stat-note">從校園到國家級地標</div>
        </div>

        <div class="stat-cell">
          <svg v-if="theme === 'illustrated'" class="stat-feather-icon" viewBox="0 0 48 48" fill="none" aria-hidden="true">
            <path d="M10 38C18 30 30 18 39 9C39 18 33 28 24 34C19 37 14 38 10 38Z" fill="#8BB0B8" fill-opacity="0.45" stroke="#2B4C3B" stroke-width="1.5" />
            <path d="M8 40L37 11" stroke="#2B4C3B" stroke-width="1.4" stroke-linecap="round" />
          </svg>
          <div class="stat-num font-serif tabular-nums">{{ summary.totalSheets }}</div>
          <div class="stat-unit">片友善窗貼</div>
          <div class="stat-note">每片 60×120 cm 靜電貼</div>
        </div>

        <div class="stat-cell">
          <img v-if="theme === 'illustrated'" :src="assetPath('images/bird-dove.png')" alt="" class="stat-bird-icon wide" />
          <div class="stat-num font-serif tabular-nums">
            {{ summary.totalAreaSqm }}<span class="unit-sup">m²</span>
          </div>
          <div class="stat-unit">累計防護面積</div>
          <div class="stat-note">逾半座標準籃球場大小</div>
        </div>

        <div class="stat-cell">
          <img v-if="theme === 'illustrated'" :src="assetPath('images/bird-magpie.png')" alt="" class="stat-bird-icon" />
          <div class="stat-num font-serif tabular-nums">{{ summary.totalRegions }}</div>
          <div class="stat-unit">縣市涵蓋（含金馬）</div>
          <div class="stat-note">從本島都會延伸至花東與金馬離島</div>
        </div>
      </div>

      <!-- 校園主力與雙軌擴散洞察條 -->
      <div class="insights-row">
        <div class="insight-box">
          <div class="insight-head">
            <span class="insight-title">哪些地方一起加入？</span>
            <span class="insight-highlight tabular-nums">{{ summary.schoolPct }}% 來自各級學校</span>
          </div>
          <div class="stacked-bar" role="img" aria-label="場域類型比例分布">
            <div
              class="seg seg-school"
              :style="{ width: pct(summary.schoolCount) + '%' }"
              :title="`各級校園 ${summary.schoolCount} 處`"
            ></div>
            <div
              class="seg seg-landmark"
              :style="{ width: pct(summary.landmarkCount) + '%' }"
              :title="`公有與生態地標 ${summary.landmarkCount} 處`"
            ></div>
            <div
              class="seg seg-residence"
              :style="{ width: pct(summary.residenceCount) + '%' }"
              :title="`民間住宅與社區 ${summary.residenceCount} 處`"
            ></div>
            <div
              class="seg seg-commercial"
              :style="{ width: pct(summary.commercialCount) + '%' }"
              :title="`友善店面與辦公 ${summary.commercialCount} 處`"
            ></div>
          </div>
          <div class="bar-legend">
            <span><i class="dot school"></i>各級校園 {{ summary.schoolCount }}</span>
            <span><i class="dot landmark"></i>公有與生態地標 {{ summary.landmarkCount }}</span>
            <span><i class="dot residence"></i>民間住宅 {{ summary.residenceCount }}</span>
            <span><i class="dot commercial"></i>友善店面 {{ summary.commercialCount }}</span>
          </div>
        </div>

        <div class="insight-box">
          <div class="insight-head">
            <span class="insight-title">大家從哪裡得知活動？</span>
            <span class="insight-highlight">公文與社群雙軌傳播</span>
          </div>
          <div class="channel-pills">
            <div v-for="item in summary.sourceBreakdown" :key="item.source" class="channel-item">
              <span class="channel-name">{{ item.source }}</span>
              <span class="channel-val tabular-nums">{{ item.count }} 筆</span>
            </div>
          </div>
          <p class="channel-footnote">（此題為選填，有效回覆共 68 筆，其餘未填）</p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { assetPath } from '../services/dataService';

const props = defineProps({
  summary: {
    type: Object,
    required: true,
  },
  theme: {
    type: String,
    default: 'editorial',
  },
});

const pct = (val) => {
  if (!props.summary.totalApplications) return 0;
  return (val / props.summary.totalApplications) * 100;
};
</script>

<style scoped>
.stats-strip-section {
  position: relative;
  overflow: hidden;
  padding: 24px 0 64px;
}

.stats-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center 42%;
  opacity: 0.16;
  pointer-events: none;
  filter: saturate(0.8);
  mask-image: linear-gradient(180deg, transparent 0%, black 18%, black 82%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, black 18%, black 82%, transparent 100%);
}

.stats-inner {
  position: relative;
  z-index: 2;
}

.stats-header {
  text-align: center;
  margin-bottom: 20px;
}

.botanical-divider {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  margin-bottom: 12px;
}

.div-line {
  flex: 1;
  max-width: 180px;
  height: 1px;
  background-color: var(--hairline-strong);
}

.leaf-svg {
  width: 110px;
  height: 20px;
}

.stat-bird-icon {
  height: 44px;
  width: auto;
  margin: 0 auto 10px;
  object-fit: contain;
}

.stat-bird-icon.wide {
  height: 38px;
  margin-top: 4px;
  margin-bottom: 12px;
}

.stat-feather-icon {
  width: 42px;
  height: 42px;
  margin: 0 auto 12px;
  display: block;
}

.stats-eyebrow {
  font-size: 0.78rem;
  letter-spacing: 0.16em;
  color: var(--ink-muted);
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  border-top: 1px solid var(--hairline-strong);
  border-bottom: 1px solid var(--hairline-strong);
}

.stat-cell {
  padding: 34px 16px;
  text-align: center;
  border-right: 1px solid var(--hairline);
}

.stat-cell:last-child {
  border-right: none;
}

.stat-num {
  font-size: clamp(2.2rem, 3.6vw, 3.1rem);
  color: var(--ink-primary);
  line-height: 1.1;
  margin-bottom: 8px;
}

.unit-sup {
  font-size: 0.48em;
  margin-left: 3px;
  font-weight: 500;
}

.stat-unit {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--ink-primary);
  margin-bottom: 4px;
}

.stat-note {
  font-size: 0.78rem;
  color: var(--ink-muted);
}

.insights-row {
  display: grid;
  grid-template-columns: 1.25fr 0.75fr;
  gap: 24px;
  margin-top: 28px;
}

.insight-box {
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline);
  padding: 22px 24px;
}

.insight-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 14px;
}

.insight-title {
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--ink-primary);
}

.insight-highlight {
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--accent-terracotta);
}

.stacked-bar {
  display: flex;
  height: 12px;
  border-radius: 999px;
  overflow: hidden;
  background-color: var(--bg-paper-alt);
  margin-bottom: 14px;
}

.seg-school { background-color: #2B5946; }
.seg-landmark { background-color: #C87D55; }
.seg-residence { background-color: #7FA6B2; }
.seg-commercial { background-color: #B4A68A; }

.bar-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 18px;
  font-size: 0.8rem;
  color: var(--ink-secondary);
}

.dot {
  display: inline-block;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  margin-right: 6px;
  vertical-align: middle;
}
.dot.school { background-color: #2B5946; }
.dot.landmark { background-color: #C87D55; }
.dot.residence { background-color: #7FA6B2; }
.dot.commercial { background-color: #B4A68A; }

.channel-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.channel-item {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  font-size: 0.82rem;
}

.channel-name {
  color: var(--ink-secondary);
}

.channel-val {
  font-weight: 700;
  color: var(--ink-primary);
}

.channel-footnote {
  margin-top: 10px;
  font-size: 0.74rem;
  color: var(--ink-muted);
}

@media (max-width: 820px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .stat-cell {
    padding: 24px 12px;
    border-bottom: 1px solid var(--hairline);
  }
  .stat-cell:nth-child(2n) {
    border-right: none;
  }
  .stat-cell:nth-child(n + 3) {
    border-bottom: none;
  }
  .insights-row {
    grid-template-columns: 1fr;
  }
}
</style>
