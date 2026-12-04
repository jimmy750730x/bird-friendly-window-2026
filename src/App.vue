<template>
  <div class="page-shell">
    <EditorialNav />

    <main v-if="windowData">
      <!-- 【起】首屏與真實窗殺現場 -->
      <HeroSection :summary="windowData.summary" />

      <!-- 雜誌極細線成果大數據條 -->
      <ImpactStatsStrip :summary="windowData.summary" />

      <!-- 【承】貼內側 vs 貼外側反光透視模擬 -->
      <WindowSimulator :summary="windowData.summary" />

      <!-- 【承】2 題防窗殺迷思互動小測驗 -->
      <MythQuizSection :summary="windowData.summary" />

      <!-- 【轉】全台 90 處 Google Maps 互動地圖 + 街景 -->
      <InteractiveMapSection
        :records="windowData.records"
        :featured-landmarks="windowData.featuredLandmarks"
        :summary="windowData.summary"
      />

      <!-- 【轉】Before / After 改造實景預告（敬請期待） -->
      <BeforeAfterPreview />

      <!-- 【合】居家 DIY 5x5cm 窗貼估算器與施工 5 步驟 -->
      <DiyCalculatorSection />

      <!-- 【合】鳥撞急救 3 步驟與共同主辦頁尾 -->
      <RescueAndFooter />
    </main>

    <div v-else-if="loadError" class="state-box">
      <p>{{ loadError }}</p>
    </div>

    <div v-else class="state-box">
      <div class="loading-dots">◎ ◎</div>
      <p>正在載入 2026 百家貼貼成果誌…</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { fetchWindowData } from './services/dataService';
import EditorialNav from './components/EditorialNav.vue';
import HeroSection from './components/HeroSection.vue';
import ImpactStatsStrip from './components/ImpactStatsStrip.vue';
import WindowSimulator from './components/WindowSimulator.vue';
import MythQuizSection from './components/MythQuizSection.vue';
import InteractiveMapSection from './components/InteractiveMapSection.vue';
import BeforeAfterPreview from './components/BeforeAfterPreview.vue';
import DiyCalculatorSection from './components/DiyCalculatorSection.vue';
import RescueAndFooter from './components/RescueAndFooter.vue';

const windowData = ref(null);
const loadError = ref('');

onMounted(async () => {
  try {
    windowData.value = await fetchWindowData();
  } catch (err) {
    console.error(err);
    loadError.value = '成果資料載入失敗，請重新整理頁面。';
  }
});
</script>

<style scoped>
.page-shell {
  min-height: 100vh;
}

.state-box {
  min-height: 60vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  color: var(--ink-secondary);
}

.loading-dots {
  font-size: 1.5rem;
  color: var(--accent-terracotta);
  letter-spacing: 0.2em;
}
</style>
