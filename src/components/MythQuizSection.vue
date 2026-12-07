<template>
  <section class="editorial-section quiz-section">
    <div
      class="quiz-photo-bg"
      :style="{ backgroundImage: `url(${assetPath('images/photos/bg-drongo-sky.webp')})` }"
      aria-hidden="true"
    ></div>
    <div class="editorial-container quiz-content">
      <div class="quiz-intro">
        <div>
          <span class="section-kicker">Interactive Quiz · 30 秒小測驗</span>
          <h2 class="section-title">你比 90 位申請者更懂防窗殺嗎？</h2>
        </div>
        <p class="quiz-sub">
          這兩題直接取自「百家貼貼」真實申請前測。點選你的直覺答案，看看自己與全台 90 位熱心申請者的結果對比！
        </p>
      </div>

      <div class="quiz-grid">
        <article
          v-for="(q, qIdx) in questions"
          :key="q.id"
          class="quiz-card"
        >
          <div class="quiz-num">Q{{ qIdx + 1 }} / 02</div>
          <h3 class="font-serif quiz-q">{{ q.title }}</h3>

          <div class="quiz-options">
            <button
              v-for="opt in q.options"
              :key="opt.id"
              type="button"
              :class="[
                'quiz-opt',
                {
                  selected: answers[q.id] === opt.id,
                  correct: answers[q.id] && opt.isCorrect,
                  wrong: answers[q.id] === opt.id && !opt.isCorrect,
                },
              ]"
              @click="selectAnswer(q.id, opt.id)"
            >
              <span class="opt-key">{{ opt.id }}</span>
              <span class="opt-text">{{ opt.text }}</span>
            </button>
          </div>

          <transition name="fade-up" mode="out-in">
            <div v-if="getChosenOption(q)" :key="answers[q.id]" class="quiz-feedback">
              <div class="fb-head">
                <strong>{{ getChosenOption(q).feedbackTitle }}</strong>
              </div>
              <p class="fb-body">{{ getChosenOption(q).feedback }}</p>
              <div class="fb-stat">
                <span class="stat-tag">90 位申請者真實前測</span>
                <span>{{ q.realStatText }}</span>
              </div>
            </div>
          </transition>
        </article>
      </div>
    </div>
  </section>
</template>

<script setup>
import { reactive, computed } from 'vue';
import { assetPath } from '../services/dataService';

const props = defineProps({
  summary: {
    type: Object,
    required: true,
  },
});

const answers = reactive({});

const questions = computed(() => [
  {
    id: 'q2',
    title: '為了讓鳥類看見玻璃窗戶，下列哪一種防撞布置最有效？',
    options: [
      {
        id: 'A',
        text: '在玻璃角落貼上一張老鷹（猛禽）剪影貼紙',
        isCorrect: false,
        feedbackTitle: '✕ 這是台灣最常見的防撞迷思！',
        feedback:
          '研究顯示，單貼一兩張猛禽貼紙幾乎無效——野鳥不會因為角落有剪影就不敢靠近，牠們只會避開「貼紙本身那一小塊」，依然會直接撞上旁邊大片反光玻璃。唯有依 5×5 公分間距佈滿整面窗戶，才能讓野鳥判斷「鑽不過去」而主動繞飛。',
      },
      {
        id: 'B',
        text: '把室內的窗簾全部拉起來',
        isCorrect: false,
        feedbackTitle: '✕ 拉上窗簾反而可能讓反光更像鏡子！',
        feedback:
          '拉上室內窗簾（尤其是深色窗簾）雖然能擋住「穿透感」，但白天室外光線比室內亮得多，反而會讓玻璃表層變成一面更清晰的鏡子，把戶外的天空與綠樹倒映得更逼真。要讓野鳥看見玻璃，仍須在窗戶外側以 5×5 公分間距佈滿點或線。',
      },
      {
        id: 'C',
        text: '遵循 5×5 公分間距，在玻璃佈滿點或線',
        isCorrect: true,
        feedbackTitle: '✓ 答對了！觀念非常正確',
        feedback:
          '沒錯！當整面玻璃上的視覺記號間距縮短到 5×5 公分以內，空隙小到野鳥會判斷「無法穿越」，就能從遠處主動轉彎閃避，大幅降低撞窗風險。',
      },
    ],
    realStatText: `本次申請者已有 ${(100 - props.summary.quizStats.q2WrongPct).toFixed(1)}% 掌握 5×5cm 規則，但仍有 ${props.summary.quizStats.q2RaptorMythPct}% 停留在「猛禽貼紙」的舊迷思。`,
  },
  {
    id: 'q3',
    title: '友善防撞窗貼或點陣記號，應優先施作在玻璃的哪一側？',
    options: [
      {
        id: 'A',
        text: '玻璃窗戶外側（直接接觸室外空氣的一面）',
        isCorrect: true,
        feedbackTitle: '✓ 答對了！抓住了最關鍵的細節',
        feedback:
          '完全正確！貼在直接接觸室外空氣的那一面，才能在第一時間打破玻璃表面的天空與樹影倒影，讓高速飛行的野鳥清楚看見障礙物。',
      },
      {
        id: 'B',
        text: '玻璃窗戶內側（避免風吹日曬）',
        isCorrect: false,
        feedbackTitle: '✕ 擔心日曬而貼在裡面，防護效果會大打折扣！',
        feedback:
          '這是最容易踩到的實作盲區！白天室外光線遠強於室內，玻璃外層會形成強烈的天空與樹影倒影，貼在室內側的點點會直接被表層反光蓋掉，從鳥的視角幾乎看不見。若擔心貼紙邊緣翹起，建議仍貼在外側並用透明膠帶封邊，或改用白色油漆筆、垂掛防撞繩。',
      },
      {
        id: 'C',
        text: '貼內側或外側效果都一樣',
        isCorrect: false,
        feedbackTitle: '✕ 內側與外側的效果其實天差地遠！',
        feedback:
          '從室內往外看，貼哪一面似乎差不多；但從室外飛來的野鳥眼中看，玻璃表面會像鏡子般反射藍天與樹林。貼在「內側」的記號會被鏡面反光吃掉，唯有貼在與室外空氣接觸的「外側」，才能直接截斷反光、真正發揮警示作用。（您可以回頭滑動上方的「光學模擬器」親眼對比！）',
      },
    ],
    realStatText: `高達 ${props.summary.quizStats.q3WrongSidePct}% 的申請者一開始答錯（${props.summary.quizStats.q3InsidePct}% 選內側、${props.summary.quizStats.q3BothPct}% 認為兩側皆可），這也是本計畫最重要的科普突破！`,
  },
]);

const selectAnswer = (qId, optId) => {
  answers[qId] = optId;
};

const getChosenOption = (q) => {
  if (!answers[q.id]) return null;
  return q.options.find((o) => o.id === answers[q.id]) || null;
};
</script>

<style scoped>
.quiz-section {
  position: relative;
  overflow: hidden;
  padding-top: 72px;
  padding-bottom: 72px;
}

.quiz-photo-bg {
  position: absolute;
  inset: 0;
  background-size: cover;
  background-position: center 35%;
  opacity: 0.16;
  pointer-events: none;
  filter: saturate(0.7);
  mask-image: linear-gradient(180deg, transparent 0%, black 22%, black 78%, transparent 100%);
  -webkit-mask-image: linear-gradient(180deg, transparent 0%, black 22%, black 78%, transparent 100%);
}

.quiz-content {
  position: relative;
  z-index: 2;
}

.quiz-intro {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 32px;
  margin-bottom: 32px;
  flex-wrap: wrap;
}

.quiz-sub {
  max-width: 420px;
  font-size: 0.94rem;
  color: var(--ink-secondary);
}

.quiz-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
}

.quiz-card {
  background-color: var(--bg-surface);
  border: 1px solid var(--hairline);
  padding: 28px;
  display: flex;
  flex-direction: column;
}

.quiz-num {
  font-size: 0.76rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: var(--accent-terracotta);
  margin-bottom: 10px;
}

.quiz-q {
  font-size: 1.18rem;
  color: var(--ink-primary);
  margin-bottom: 20px;
  line-height: 1.5;
}

.quiz-options {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.quiz-opt {
  min-height: 48px;
  padding: 11px 14px;
  background-color: var(--bg-paper);
  border: 1px solid var(--hairline);
  border-radius: 4px;
  display: flex;
  align-items: center;
  gap: 12px;
  text-align: left;
  color: var(--ink-primary);
  font-size: 0.9rem;
  transition: all 0.2s ease;
}

.quiz-opt:hover {
  border-color: var(--ink-primary);
  background-color: #EFECE4;
}

.quiz-opt.correct {
  background-color: #E5F3EC;
  border-color: #255943;
  color: #16402E;
}

.quiz-opt.wrong {
  background-color: #FDECE8;
  border-color: #C24B36;
  color: #8A2C1C;
}

.opt-key {
  flex-shrink: 0;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  border: 1px solid currentColor;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.76rem;
  font-weight: 700;
}

.quiz-feedback {
  margin-top: 18px;
  padding: 16px;
  background-color: var(--bg-paper);
  border-left: 3px solid var(--ink-primary);
  font-size: 0.88rem;
}

.fb-head {
  color: var(--ink-primary);
  margin-bottom: 6px;
}

.fb-body {
  color: var(--ink-secondary);
  line-height: 1.75;
  margin-bottom: 12px;
}

.fb-stat {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding-top: 10px;
  border-top: 1px dashed var(--hairline-strong);
  font-size: 0.82rem;
  color: var(--ink-primary);
}

.stat-tag {
  display: inline-block;
  align-self: flex-start;
  padding: 2px 8px;
  background-color: var(--accent-terracotta);
  color: #fff;
  font-size: 0.7rem;
  font-weight: 600;
  border-radius: 2px;
}

.fade-up-enter-active {
  transition: opacity 0.25s ease, transform 0.25s ease;
}
.fade-up-enter-from {
  opacity: 0;
  transform: translateY(6px);
}

@media (max-width: 820px) {
  .quiz-grid {
    grid-template-columns: 1fr;
  }
  .quiz-card {
    padding: 20px;
  }
}
</style>
