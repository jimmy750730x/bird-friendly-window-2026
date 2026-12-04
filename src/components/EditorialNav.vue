<template>
  <header :class="['editorial-nav', { scrolled: isScrolled }]">
    <div class="editorial-container nav-inner">
      <a href="#top" class="brand" @click="menuOpen = false">
        <img :src="assetPath('images/bird-dove.png')" alt="百家貼貼" class="brand-bird" />
        <div class="brand-text">
          <span class="brand-title font-serif">百家貼貼</span>
          <span class="brand-sub">Bird-Friendly Window 2026</span>
        </div>
      </a>

      <nav class="desktop-links" aria-label="章節導覽">
        <a href="#origin" class="nav-link"><span class="ch">起</span> 看不見的高牆</a>
        <a href="#science" class="nav-link"><span class="ch">承</span> 破除窗殺迷思</a>
        <a href="#action" class="nav-link"><span class="ch">轉</span> 全台行動地圖</a>
        <a href="#diy" class="nav-link"><span class="ch">合</span> 居家 DIY 指南</a>
      </nav>

      <button
        class="mobile-toggle"
        type="button"
        :aria-expanded="menuOpen"
        aria-label="切換選單"
        @click="menuOpen = !menuOpen"
      >
        <span :class="['bar', { open: menuOpen }]"></span>
        <span :class="['bar', { open: menuOpen }]"></span>
      </button>
    </div>

    <transition name="slide-fade">
      <div v-if="menuOpen" class="mobile-drawer">
        <a href="#origin" class="drawer-link" @click="menuOpen = false">
          <span class="ch">起</span> 看不見的隱形高牆
        </a>
        <a href="#science" class="drawer-link" @click="menuOpen = false">
          <span class="ch">承</span> 貼內側還是外側？破除迷思
        </a>
        <a href="#action" class="drawer-link" @click="menuOpen = false">
          <span class="ch">轉</span> 全台 90 處行動地圖與成果
        </a>
        <a href="#diy" class="drawer-link" @click="menuOpen = false">
          <span class="ch">合</span> 居家 5×5cm DIY 與急救指南
        </a>
      </div>
    </transition>
  </header>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { assetPath } from '../services/dataService';

const isScrolled = ref(false);
const menuOpen = ref(false);

const onScroll = () => {
  isScrolled.value = window.scrollY > 24;
};

onMounted(() => window.addEventListener('scroll', onScroll, { passive: true }));
onUnmounted(() => window.removeEventListener('scroll', onScroll));
</script>

<style scoped>
.editorial-nav {
  position: sticky;
  top: 0;
  z-index: 50;
  background-color: rgba(247, 245, 240, 0.88);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--hairline);
  transition: box-shadow 0.25s ease, background-color 0.25s ease;
}

.editorial-nav.scrolled {
  background-color: rgba(247, 245, 240, 0.96);
  box-shadow: 0 4px 20px rgba(30, 58, 47, 0.06);
}

.nav-inner {
  height: 68px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  color: var(--ink-primary);
}

.brand-bird {
  width: 36px;
  height: 36px;
  object-fit: contain;
}

.brand-text {
  display: flex;
  flex-direction: column;
  line-height: 1.15;
}

.brand-title {
  font-size: 1.05rem;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.brand-sub {
  font-size: 0.68rem;
  letter-spacing: 0.06em;
  color: var(--ink-muted);
}

.desktop-links {
  display: flex;
  align-items: center;
  gap: 28px;
}

.nav-link {
  text-decoration: none;
  color: var(--ink-secondary);
  font-size: 0.9rem;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 0;
  border-bottom: 1.5px solid transparent;
  transition: color 0.2s, border-color 0.2s;
}

.nav-link:hover {
  color: var(--ink-primary);
  border-bottom-color: var(--accent-terracotta);
}

.ch {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 20px;
  height: 20px;
  font-family: var(--font-serif);
  font-size: 0.72rem;
  font-weight: 700;
  color: var(--accent-terracotta);
  border: 1px solid rgba(200, 125, 85, 0.45);
  border-radius: 50%;
}

.mobile-toggle {
  display: none;
  width: 44px;
  height: 44px;
  background: transparent;
  border: 1px solid var(--hairline-strong);
  border-radius: 8px;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 6px;
}

.bar {
  display: block;
  width: 20px;
  height: 1.5px;
  background-color: var(--ink-primary);
  transition: transform 0.25s ease;
}

.bar.open:first-child {
  transform: translateY(3.75px) rotate(45deg);
}

.bar.open:last-child {
  transform: translateY(-3.75px) rotate(-45deg);
}

.mobile-drawer {
  background-color: var(--bg-paper);
  border-top: 1px solid var(--hairline);
  padding: 12px 20px 20px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.drawer-link {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 13px 6px;
  text-decoration: none;
  color: var(--ink-primary);
  font-size: 0.96rem;
  font-weight: 500;
  border-bottom: 1px solid var(--hairline);
}

.drawer-link:last-child {
  border-bottom: none;
}

.slide-fade-enter-active,
.slide-fade-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.slide-fade-enter-from,
.slide-fade-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}

@media (max-width: 860px) {
  .desktop-links {
    display: none;
  }
  .mobile-toggle {
    display: flex;
  }
}
</style>
