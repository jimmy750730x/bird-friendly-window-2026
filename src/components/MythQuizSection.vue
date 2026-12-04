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

          <transition name="fade-up">
            <div v-if="answers[q.id]" class="quiz-feedback">
              <div class="fb-head">
                <strong v-if="isCorrect(q)">✓ 答對了！觀念非常正確</strong>
                <strong v-else>✕ 差一點！這正是多數人最常掉入的迷思</strong>
              </div>
              <p class="fb-body">{{ q.explanation }}</p>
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
      { id: 'A', text: '在玻璃角落貼上一張老鷹（猛禽）剪影貼紙', isCorrect: false },
      { id: 'B', text: '把室內的窗簾全部拉起來', isCorrect: false },
      { id: 'C', text: '遵循 5×5 公分間距，在玻璃佈滿點或線', isCorrect: true },
    ],
    explanation:
      '貼單一張猛禽貼紙幾乎無效！鳥類只會避開「貼紙本身那一小塊」，依然會直接撞上旁邊大片空白反光玻璃。唯有密集的 5×5cm 間距才能讓鳥類知道整面玻璃無法飛過。',
    realStatText: `本次申請者已有 ${(100 - props.summary.quizStats.q2WrongPct).toFixed(1)}% 掌握 5×5cm 規則，但仍有 ${props.summary.quizStats.q2RaptorMythPct}% 停留在「猛禽貼紙」的舊迷思。`,
  },
  {
    id: 'q3',
    title: '友善防撞窗貼或點陣記號，應優先施作在玻璃的哪一側？',
    options: [
      { id: 'A', text: '玻璃窗戶外側（直接接觸室外空氣的一面）', isCorrect: true },
      { id: 'B', text: '玻璃窗戶內側（避免風吹日曬）', isCorrect: false },
      { id: 'C', text: '貼內側或外側效果都一樣', isCorrect: false },
    ],
    explanation:
      '白天室外光線強於室內，玻璃表層會像鏡子一樣反射天空與樹影。貼在內側會被外層反光遮蔽，唯有貼在「外側」才能真正截斷鏡面反射。',
    realStatText: `高達 ${props.summary.quizStats.q3WrongSidePct}% 的申請者一開始答錯（${props.summary.quizStats.q3InsidePct}% 選內側、${props.summary.quizStats.q3BothPct}% 認為兩側皆可），這也是本計畫最重要的科普突破！`,
  },
]);

const selectAnswer = (qId, optId) => {
  answers[qId] = optId;
};

const isCorrect = (q) => {
  const chosen = q.options.find((o) => o.id === answers[q.id]);
  return Boolean(chosen && chosen.isCorrect);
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
