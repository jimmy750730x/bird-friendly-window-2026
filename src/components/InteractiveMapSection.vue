<template>
  <section id="action" class="editorial-section alt-bg map-section">
    <div
      v-if="theme !== 'illustrated'"
      class="map-photo-bg"
      :style="{ backgroundImage: `url(${assetPath('images/photos/bg-barbet-flight-2.webp')})` }"
      aria-hidden="true"
    ></div>
    <div class="editorial-container map-inner">
      <div class="map-head">
        <div>
          <span class="section-kicker">Chapter 03 · 轉｜跨海響應的公民行動</span>
          <h2 class="section-title">全台 90 處友善之窗行動地圖</h2>
          <p class="section-lead">
            從雙北都會校園到花東縱谷，更跨海抵達金門國家公園與馬祖東引國中小。
            可自由切換「點位圖 / 熱度圖」、依場域篩選，點擊公有場域還可開啟 <strong>Google 街景</strong>觀察周邊玻璃環境。
          </p>
        </div>
      </div>

      <!-- 1. 精選指標地標快速飛往膠囊 -->
      <div class="landmark-bar">
        <span class="bar-label">快速前往代表場域：</span>
        <div class="landmark-scroll no-scrollbar">
          <button
            v-for="lm in featuredLandmarks"
            :key="lm.id"
            type="button"
            :class="['landmark-chip', { active: activeLandmarkId === lm.id }]"
            @click="flyToLandmark(lm)"
          >
            <span class="lm-region">{{ lm.region }}</span>
            <span>{{ lm.label }}</span>
          </button>
        </div>
      </div>

      <!-- 2. 地圖控制工具列（模式切換 + 場域篩選） -->
      <div class="map-toolbar">
        <div class="mode-switch" role="group" aria-label="地圖模式切換">
          <button
            type="button"
            :class="['mode-btn', { active: mapMode === 'marker' }]"
            @click="setMapMode('marker')"
          >
            📍 點位圖
          </button>
          <button
            type="button"
            :class="['mode-btn', { active: mapMode === 'heatmap' }]"
            @click="setMapMode('heatmap')"
          >
            🔥 熱度圖
          </button>
        </div>

        <div class="filter-scroll no-scrollbar">
          <button
            v-for="cat in categoryTabs"
            :key="cat.id"
            type="button"
            :class="['filter-chip', { active: selectedCategory === cat.id }]"
            @click="selectedCategory = cat.id"
          >
            <i v-if="cat.color" class="cat-dot" :style="{ backgroundColor: cat.color }"></i>
            {{ cat.label }}
            <span class="chip-cnt tabular-nums">{{ cat.count }}</span>
          </button>
        </div>

        <button type="button" class="reset-btn" @click="resetTaiwanView" title="回到全台灣視角">
          ↺ 全台視角
        </button>
      </div>

      <!-- 3. Google Maps 主容器 -->
      <div class="map-frame">
        <div ref="mapContainer" class="google-map-canvas"></div>

        <!-- 選中場域的浮動資訊卡（手機與桌機皆好讀，取代原生難按的 InfoWindow） -->
        <transition name="card-slide">
          <div v-if="selectedRecord" class="selected-card">
            <button type="button" class="card-close" aria-label="關閉資訊" @click="selectedRecord = null">
              ✕
            </button>
            <div class="card-meta">
              <span class="meta-region">{{ selectedRecord.region }}</span>
              <span class="meta-cat">{{ selectedRecord.categoryLabel }}</span>
              <span v-if="!selectedRecord.isPublicVenue" class="meta-privacy">已去識別化保護</span>
            </div>
            <h3 class="font-serif card-title">{{ selectedRecord.displayName }}</h3>
            <p v-if="activeLandmarkDesc" class="card-landmark-desc">{{ activeLandmarkDesc }}</p>

            <div class="card-stats">
              <div>
                <span class="cs-label">申請片數</span>
                <strong class="tabular-nums">{{ selectedRecord.sheets }} 片（{{ selectedRecord.areaSqm }} m²）</strong>
              </div>
              <div>
                <span class="cs-label">現場紀錄</span>
                <strong>{{ selectedRecord.collisionStatus }}</strong>
              </div>
            </div>

            <div class="card-footer">
              <button
                v-if="selectedRecord.allowStreetView"
                type="button"
                class="sv-btn"
                @click="openStreetView(selectedRecord)"
              >
                👁️ 查看此處 Google 街景
              </button>
              <span v-else class="privacy-note">
                🛡️ 私人住宅已模糊座標（±250m）並隱藏門牌與街景以保護個資
              </span>
            </div>
          </div>
        </transition>

        <!-- 左下角圖例與行動端提示 -->
        <div class="map-footer-note">
          <span>顯示中：<strong>{{ filteredRecords.length }}</strong> 處場域</span>
          <span class="mobile-hint">（手機瀏覽：雙指縮放與拖曳地圖）</span>
        </div>
      </div>
    </div>

    <!-- 4. Google 街景圖 Modal（附尋找高風險玻璃提示） -->
    <transition name="modal-fade">
      <div v-if="svModalOpen" class="sv-backdrop" @click.self="closeStreetView">
        <div class="sv-modal">
          <div class="sv-header">
            <div>
              <div class="sv-kicker">Google Street View · 生態現場觀察</div>
              <h3 class="font-serif sv-title">{{ svTarget?.displayName }}</h3>
            </div>
            <button type="button" class="sv-close" aria-label="關閉街景" @click="closeStreetView">
              ✕
            </button>
          </div>

          <div class="sv-guide-banner">
            🔍 試著轉動街景視角，找找看這棟建築周邊有哪些「大面積透明玻璃」或「容易倒映綠樹天空的窗戶」？
          </div>

          <div class="sv-body">
            <div ref="svContainer" class="sv-canvas"></div>
            <div v-if="svError" class="sv-empty">
              <p>{{ svError }}</p>
              <a
                v-if="svTarget"
                :href="`https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=${svTarget.lat},${svTarget.lng}`"
                target="_blank"
                rel="noopener"
                class="sv-ext-link"
              >
                改由 Google Maps App 開啟 →
              </a>
            </div>
          </div>
        </div>
      </div>
    </transition>
  </section>
</template>

<script setup>
import { ref, computed, watch, onMounted, onUnmounted, nextTick } from 'vue';
import { assetPath } from '../services/dataService';

const props = defineProps({
  records: { type: Array, required: true },
  featuredLandmarks: { type: Array, required: true },
  summary: { type: Object, required: true },
  theme: { type: String, default: 'editorial' },
});

const mapContainer = ref(null);
const svContainer = ref(null);

const mapMode = ref('marker'); // 'marker' | 'heatmap'
const selectedCategory = ref('all');
const selectedRecord = ref(null);
const activeLandmarkId = ref(null);
const activeLandmarkDesc = ref('');

const svModalOpen = ref(false);
const svTarget = ref(null);
const svError = ref('');

let map = null;
let markers = [];
let customHeatmap = null;
let streetViewPano = null;

const CATEGORY_COLORS = {
  school: '#2B5946',
  landmark: '#C87D55',
  residence: '#5D8A96',
  commercial: '#9E8C68',
};

const categoryTabs = computed(() => [
  { id: 'all', label: '全部場域', count: props.records.length, color: null },
  { id: 'school', label: '各級校園', count: props.summary.schoolCount, color: CATEGORY_COLORS.school },
  { id: 'landmark', label: '公有與生態地標', count: props.summary.landmarkCount, color: CATEGORY_COLORS.landmark },
  { id: 'residence', label: '民間住宅', count: props.summary.residenceCount, color: CATEGORY_COLORS.residence },
  { id: 'commercial', label: '友善店面', count: props.summary.commercialCount, color: CATEGORY_COLORS.commercial },
]);

const filteredRecords = computed(() => {
  if (selectedCategory.value === 'all') return props.records;
  return props.records.filter((r) => r.category === selectedCategory.value);
});

// Editorial 低飽和雜誌風 Google Maps 配色
const EDITORIAL_MAP_STYLE = [
  { elementType: 'geometry', stylers: [{ color: '#F3EFE6' }] },
  { elementType: 'labels.text.fill', stylers: [{ color: '#465A50' }] },
  { elementType: 'labels.text.stroke', stylers: [{ color: '#F7F5F0' }] },
  { featureType: 'water', elementType: 'geometry', stylers: [{ color: '#D4E4E8' }] },
  { featureType: 'landscape.natural', elementType: 'geometry', stylers: [{ color: '#E3EBDD' }] },
  { featureType: 'poi.park', elementType: 'geometry', stylers: [{ color: '#D3E2CD' }] },
  { featureType: 'road', elementType: 'geometry', stylers: [{ color: '#FFFFFF' }] },
  { featureType: 'road.highway', elementType: 'geometry', stylers: [{ color: '#E8DFCF' }] },
  { featureType: 'poi.business', stylers: [{ visibility: 'off' }] },
  { featureType: 'transit', stylers: [{ visibility: 'off' }] },
];

// 第二版：自然插畫風繪本色系 Google Maps 配色（柔和鼠尾草綠陸地＋淡藍海洋）
const ILLUSTRATED_MAP_STYLE = [
  { elementType: 'geometry', stylers: [{ color: '#DDE5D4' }] },
  { elementType: 'labels.text.fill', stylers: [{ color: '#3B5445' }] },
  { elementType: 'labels.text.stroke', stylers: [{ color: '#FAF6EE' }] },
  { featureType: 'water', elementType: 'geometry', stylers: [{ color: '#B7D0D6' }] },
  { featureType: 'landscape.natural', elementType: 'geometry', stylers: [{ color: '#C6D6BC' }] },
  { featureType: 'poi.park', elementType: 'geometry', stylers: [{ color: '#B5CAA7' }] },
  { featureType: 'road', elementType: 'geometry', stylers: [{ color: '#FAF6EE' }] },
  { featureType: 'road.highway', elementType: 'geometry', stylers: [{ color: '#E8D9BE' }] },
  { featureType: 'poi.business', stylers: [{ visibility: 'off' }] },
  { featureType: 'transit', stylers: [{ visibility: 'off' }] },
];

// 256 階自然色系熱度圖調色盤（避開 Google Maps 3.65+ Deprecation 與手機 WebGL 報錯）
function buildHeatmapPalette() {
  const c = document.createElement('canvas');
  c.width = 1;
  c.height = 256;
  const ctx = c.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, 0, 256);
  g.addColorStop(0.0, 'rgba(116, 179, 134, 0)');
  g.addColorStop(0.18, 'rgba(116, 179, 134, 0.55)');
  g.addColorStop(0.42, 'rgba(92, 164, 169, 0.78)');
  g.addColorStop(0.68, 'rgba(217, 148, 86, 0.88)');
  g.addColorStop(0.88, 'rgba(200, 96, 58, 0.94)');
  g.addColorStop(1.0, 'rgba(145, 45, 32, 0.96)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 1, 256);
  return ctx.getImageData(0, 0, 1, 256).data;
}

const HEATMAP_PALETTE = buildHeatmapPalette();

class EditorialCanvasHeatmap {
  constructor(googleMap, points) {
    this.map = googleMap;
    this.points = points || [];
    this.canvas = null;
    this.ctx = null;
    this.overlay = new window.google.maps.OverlayView();

    this.overlay.onAdd = () => {
      this.canvas = document.createElement('canvas');
      this.canvas.style.position = 'absolute';
      this.canvas.style.pointerEvents = 'none';
      this.ctx = this.canvas.getContext('2d');
      const panes = this.overlay.getPanes();
      if (panes && panes.overlayLayer) {
        panes.overlayLayer.appendChild(this.canvas);
      }
    };

    this.overlay.draw = () => {
      if (!this.canvas || !this.ctx || !this.points.length) return;
      const projection = this.overlay.getProjection();
      const bounds = this.map.getBounds();
      if (!projection || !bounds) return;

      const ne = projection.fromLatLngToDivPixel(bounds.getNorthEast());
      const sw = projection.fromLatLngToDivPixel(bounds.getSouthWest());
      if (!ne || !sw) return;

      const pad = 100;
      const left = Math.min(sw.x, ne.x) - pad;
      const top = Math.min(sw.y, ne.y) - pad;
      const width = Math.max(1, Math.round(Math.abs(ne.x - sw.x) + pad * 2));
      const height = Math.max(1, Math.round(Math.abs(sw.y - ne.y) + pad * 2));

      this.canvas.style.left = `${left}px`;
      this.canvas.style.top = `${top}px`;
      this.canvas.width = width;
      this.canvas.height = height;
      this.ctx.clearRect(0, 0, width, height);

      const zoom = this.map.getZoom() || 7;
      const radius = Math.max(16, Math.min(52, Math.round(18 * Math.pow(1.22, Math.max(0, zoom - 7)))));

      const shadow = document.createElement('canvas');
      shadow.width = width;
      shadow.height = height;
      const sCtx = shadow.getContext('2d');

      this.points.forEach((pt) => {
        if (pt.lat == null || pt.lng == null) return;
        const pix = projection.fromLatLngToDivPixel(new window.google.maps.LatLng(pt.lat, pt.lng));
        if (!pix) return;
        const x = pix.x - left;
        const y = pix.y - top;
        if (x < -radius || x > width + radius || y < -radius || y > height + radius) return;

        // 依申請片數微調權重
        const weight = Math.min(0.45, 0.22 + (pt.sheets || 1) * 0.05);
        const grad = sCtx.createRadialGradient(x, y, 0, x, y, radius);
        grad.addColorStop(0, `rgba(0,0,0,${weight})`);
        grad.addColorStop(0.5, `rgba(0,0,0,${weight * 0.45})`);
        grad.addColorStop(1, 'rgba(0,0,0,0)');
        sCtx.fillStyle = grad;
        sCtx.beginPath();
        sCtx.arc(x, y, radius, 0, Math.PI * 2);
        sCtx.fill();
      });

      const img = sCtx.getImageData(0, 0, width, height);
      const px = img.data;
      for (let i = 0; i < px.length; i += 4) {
        const a = px[i + 3];
        if (a > 3) {
          const pIdx = a * 4;
          px[i] = HEATMAP_PALETTE[pIdx];
          px[i + 1] = HEATMAP_PALETTE[pIdx + 1];
          px[i + 2] = HEATMAP_PALETTE[pIdx + 2];
          px[i + 3] = HEATMAP_PALETTE[pIdx + 3];
        }
      }
      this.ctx.putImageData(img, 0, 0);
    };

    this.overlay.onRemove = () => {
      if (this.canvas && this.canvas.parentNode) {
        this.canvas.parentNode.removeChild(this.canvas);
      }
      this.canvas = null;
      this.ctx = null;
    };

    this.overlay.setMap(this.map);
  }

  setMap(m) {
    if (this.overlay) this.overlay.setMap(m);
  }
}

const clearLayers = () => {
  markers.forEach((m) => m.setMap(null));
  markers = [];
  if (customHeatmap) {
    customHeatmap.setMap(null);
    customHeatmap = null;
  }
};

const renderLayers = () => {
  if (!map || !window.google?.maps) return;
  clearLayers();

  const list = filteredRecords.value;
  if (mapMode.value === 'heatmap') {
    customHeatmap = new EditorialCanvasHeatmap(map, list);
    return;
  }

  list.forEach((rec) => {
    if (rec.lat == null || rec.lng == null) return;
    const color = CATEGORY_COLORS[rec.category] || '#1E3A2F';
    const marker = new window.google.maps.Marker({
      position: { lat: rec.lat, lng: rec.lng },
      map,
      title: rec.displayName,
      icon: {
        path: window.google.maps.SymbolPath.CIRCLE,
        fillColor: color,
        fillOpacity: 0.92,
        strokeColor: '#F7F5F0',
        strokeWeight: 2,
        scale: rec.category === 'landmark' ? 9 : 7,
      },
    });

    marker.addListener('click', () => {
      activeLandmarkId.value = null;
      activeLandmarkDesc.value = '';
      selectedRecord.value = rec;
      map.panTo({ lat: rec.lat, lng: rec.lng });
      if ((map.getZoom() || 7) < 12) {
        map.setZoom(13);
      }
    });

    markers.push(marker);
  });
};

const setMapMode = (mode) => {
  mapMode.value = mode;
  if (mode === 'heatmap') {
    selectedRecord.value = null;
  }
  renderLayers();
};

const flyToLandmark = (lm) => {
  activeLandmarkId.value = lm.id;
  activeLandmarkDesc.value = lm.description;
  selectedCategory.value = 'all';
  mapMode.value = 'marker';

  const rec = props.records.find((r) => r.id === lm.recordId) || {
    id: lm.id,
    region: lm.region,
    category: 'landmark',
    categoryLabel: '公有與生態地標',
    displayName: lm.label,
    lat: lm.lat,
    lng: lm.lng,
    sheets: lm.sheets,
    areaSqm: +(lm.sheets * 0.72).toFixed(2),
    collisionStatus: '指標性生態示範場域',
    isPublicVenue: true,
    allowStreetView: true,
  };
  selectedRecord.value = rec;

  if (map) {
    map.panTo({ lat: lm.lat, lng: lm.lng });
    map.setZoom(15);
  }
};

const resetTaiwanView = () => {
  activeLandmarkId.value = null;
  activeLandmarkDesc.value = '';
  selectedRecord.value = null;
  if (map) {
    map.panTo({ lat: 23.9, lng: 120.7 });
    map.setZoom(window.innerWidth < 768 ? 7 : 8);
  }
};

const openStreetView = async (rec) => {
  svTarget.value = rec;
  svError.value = '';
  svModalOpen.value = true;
  await nextTick();

  if (!window.google?.maps || !svContainer.value) return;
  try {
    const svLib = await window.google.maps.importLibrary('streetView');
    const SVService = svLib.StreetViewService || window.google.maps.StreetViewService;
    const SVPanorama = svLib.StreetViewPanorama || window.google.maps.StreetViewPanorama;
    const okStatus = svLib.StreetViewStatus?.OK || window.google.maps.StreetViewStatus?.OK || 'OK';

    const svService = new SVService();
    svService.getPanorama(
      { location: { lat: rec.lat, lng: rec.lng }, radius: 250 },
      (data, status) => {
        if (status === okStatus && data?.location?.latLng) {
          streetViewPano = new SVPanorama(svContainer.value, {
            position: data.location.latLng,
            pov: { heading: 0, pitch: 5 },
            zoom: 1,
            addressControl: false,
            fullscreenControl: false,
          });
        } else {
          svError.value = '此場域周邊 250 公尺內暫無 Google 街景圖資，您仍可點選下方按鈕開啟 Google Maps 檢視。';
        }
      }
    );
  } catch (err) {
    console.error('Street View load error:', err);
    svError.value = '載入街景服務時發生錯誤，請稍後再試。';
  }
};

const closeStreetView = () => {
  svModalOpen.value = false;
  streetViewPano = null;
};

const initGoogleMap = async () => {
  if (!window.google?.maps?.importLibrary || !mapContainer.value) return;
  try {
    const { Map } = await window.google.maps.importLibrary('maps');
    map = new Map(mapContainer.value, {
      center: { lat: 23.9, lng: 120.7 },
      zoom: window.innerWidth < 768 ? 7 : 8,
      styles: props.theme === 'illustrated' ? ILLUSTRATED_MAP_STYLE : EDITORIAL_MAP_STYLE,
      gestureHandling: 'cooperative', // 手機單指滑動頁面、雙指操作地圖，不卡死！
      mapTypeControl: false,
      streetViewControl: false,
      fullscreenControl: true,
      clickableIcons: false,
    });
    renderLayers();
  } catch (err) {
    console.error('Google Maps init error:', err);
  }
};

watch(
  () => props.theme,
  (newTheme) => {
    if (map) {
      map.setOptions({
        styles: newTheme === 'illustrated' ? ILLUSTRATED_MAP_STYLE : EDITORIAL_MAP_STYLE,
      });
    }
  }
);

watch(selectedCategory, () => {
  renderLayers();
});

onMounted(() => {
  // 等待 Google Maps loader 就緒
  const tryInit = () => {
    if (window.google?.maps?.importLibrary) {
      initGoogleMap();
    } else {
      setTimeout(tryInit, 150);
    }
  };
  tryInit();
});

onUnmounted(() => {
  clearLayers();
});
</script>

<style scoped>
.map-section {
  position: relative;
  overflow: hidden;
}

.map-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center 20%;
  opacity: 0.14;
  pointer-events: none;
  filter: saturate(0.75);
  mask-image: linear-gradient(180deg, transparent 0%, black 15%, black 85%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, black 15%, black 85%, transparent 100%);
}

.map-inner {
  position: relative;
  z-index: 2;
}

.map-head {
  margin-bottom: 24px;
}

.landmark-bar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.bar-label {
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--ink-muted);
  white-space: nowrap;
}

.landmark-scroll,
.filter-scroll {
  display: flex;
  align-items: center;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 2px;
  -webkit-overflow-scrolling: touch;
}

.landmark-chip {
  flex-shrink: 0;
  min-height: 36px;
  padding: 5px 12px;
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline-strong);
  border-radius: 999px;
  font-size: 0.82rem;
  color: var(--ink-primary);
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s ease;
}

.landmark-chip:hover,
.landmark-chip.active {
  background-color: var(--accent-terracotta);
  border-color: var(--accent-terracotta);
  color: #fff;
}

.lm-region {
  font-size: 0.7rem;
  padding: 1px 6px;
  border-radius: 999px;
  background-color: rgba(30, 58, 47, 0.08);
}

.landmark-chip.active .lm-region,
.landmark-chip:hover .lm-region {
  background-color: rgba(255, 255, 255, 0.24);
}

.map-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 14px;
  flex-wrap: wrap;
}

.mode-switch {
  display: inline-flex;
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline-strong);
  border-radius: 4px;
  padding: 3px;
}

.mode-btn {
  min-height: 38px;
  padding: 0 14px;
  border: none;
  background: transparent;
  color: var(--ink-secondary);
  font-size: 0.86rem;
  font-weight: 600;
  border-radius: 3px;
  transition: all 0.2s;
}

.mode-btn.active {
  background-color: var(--ink-primary);
  color: #F7F5F0;
}

.filter-chip {
  flex-shrink: 0;
  min-height: 38px;
  padding: 0 12px;
  background-color: rgba(255, 255, 255, 0.72);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  font-size: 0.82rem;
  color: var(--ink-secondary);
  display: inline-flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s;
}

.filter-chip.active {
  background-color: var(--ink-primary);
  border-color: var(--ink-primary);
  color: #fff;
}

.cat-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.chip-cnt {
  opacity: 0.75;
  font-size: 0.76rem;
}

.reset-btn {
  min-height: 38px;
  padding: 0 12px;
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline-strong);
  border-radius: 4px;
  font-size: 0.82rem;
  color: var(--ink-primary);
}

.map-frame {
  position: relative;
  border: 1px solid var(--hairline-strong);
  background-color: #E8E5DC;
  box-shadow: var(--shadow-card);
}

.google-map-canvas {
  width: 100%;
  height: 540px;
}

.map-footer-note {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 16px;
  background-color: var(--bg-surface);
  border-top: 1px solid var(--hairline);
  font-size: 0.82rem;
  color: var(--ink-secondary);
}

.mobile-hint {
  color: var(--ink-muted);
  font-size: 0.76rem;
}

/* 選中場域浮動卡片 */
.selected-card {
  position: absolute;
  left: 16px;
  bottom: 52px;
  z-index: 12;
  width: 340px;
  max-width: calc(100% - 32px);
  background-color: rgba(255, 255, 255, 0.97);
  border: 1px solid var(--hairline-strong);
  box-shadow: 0 12px 32px rgba(30, 58, 47, 0.18);
  padding: 18px 20px;
}

.card-close {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 32px;
  height: 32px;
  border: none;
  background: transparent;
  color: var(--ink-muted);
  font-size: 1rem;
}

.card-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 8px;
  padding-right: 28px;
}

.meta-region,
.meta-cat,
.meta-privacy {
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: 2px;
  font-weight: 600;
}

.meta-region {
  background-color: var(--ink-primary);
  color: #fff;
}

.meta-cat {
  background-color: var(--bg-paper-alt);
  color: var(--ink-primary);
}

.meta-privacy {
  background-color: #E8F0F2;
  color: #3D6673;
}

.card-title {
  font-size: 1.12rem;
  color: var(--ink-primary);
  margin-bottom: 8px;
}

.card-landmark-desc {
  font-size: 0.84rem;
  color: var(--ink-secondary);
  line-height: 1.65;
  margin-bottom: 12px;
}

.card-stats {
  display: grid;
  grid-template-columns: 1fr;
  gap: 6px;
  padding: 10px 0;
  border-top: 1px solid var(--hairline);
  border-bottom: 1px solid var(--hairline);
  margin-bottom: 12px;
  font-size: 0.84rem;
}

.cs-label {
  color: var(--ink-muted);
  margin-right: 8px;
}

.sv-btn {
  width: 100%;
  min-height: 44px;
  background-color: var(--accent-terracotta);
  color: #fff;
  border: none;
  border-radius: 4px;
  font-size: 0.9rem;
  font-weight: 600;
  transition: background-color 0.2s;
}

.sv-btn:hover {
  background-color: var(--accent-terracotta-dark);
}

.privacy-note {
  display: block;
  font-size: 0.78rem;
  color: var(--ink-muted);
  line-height: 1.5;
}

/* 街景 Modal */
.sv-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background-color: rgba(20, 34, 28, 0.72);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
}

.sv-modal {
  width: 100%;
  max-width: 860px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline-strong);
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.35);
  overflow: hidden;
}

.sv-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 20px;
  border-bottom: 1px solid var(--hairline);
}

.sv-kicker {
  font-size: 0.72rem;
  letter-spacing: 0.1em;
  color: var(--accent-terracotta);
  font-weight: 600;
}

.sv-title {
  font-size: 1.15rem;
  color: var(--ink-primary);
}

.sv-close {
  width: 40px;
  height: 40px;
  border: 1px solid var(--hairline-strong);
  background: var(--bg-surface);
  border-radius: 50%;
  font-size: 1rem;
  color: var(--ink-primary);
}

.sv-guide-banner {
  padding: 10px 20px;
  background-color: #E8F0EC;
  color: var(--ink-primary);
  font-size: 0.85rem;
  font-weight: 500;
  border-bottom: 1px solid var(--hairline);
}

.sv-body {
  position: relative;
  height: 460px;
  background-color: #1E2825;
}

.sv-canvas {
  width: 100%;
  height: 100%;
}

.sv-empty {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 14px;
  padding: 24px;
  text-align: center;
  color: #F7F5F0;
  background-color: rgba(24, 42, 34, 0.92);
}

.sv-ext-link {
  color: #fff;
  padding: 10px 18px;
  background-color: var(--accent-terracotta);
  text-decoration: none;
  border-radius: 4px;
  font-size: 0.88rem;
}

.card-slide-enter-active,
.card-slide-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}
.card-slide-enter-from,
.card-slide-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

@media (max-width: 768px) {
  .landmark-bar {
    flex-direction: column;
    align-items: flex-start;
    gap: 8px;
  }
  .landmark-scroll,
  .filter-scroll {
    width: 100%;
  }
  .google-map-canvas {
    height: 420px;
  }
  .selected-card {
    left: 10px;
    right: 10px;
    width: auto;
    max-width: none;
    bottom: 48px;
    padding: 14px 16px;
  }
  .sv-body {
    height: 62vh;
  }
}
</style>
