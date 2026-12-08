<!-- Title slide: big left-aligned serif title on paper, dot grid on the right. -->
<template>
  <div class="slidev-layout cc-cover">
    <div class="cc-dots" aria-hidden="true" />
    <div class="cc-cover-inner">
      <slot />
    </div>
    <div v-if="$slots.bottom" class="cc-cover-bottom">
      <slot name="bottom" />
    </div>
  </div>
</template>

<style scoped>
.cc-cover {
  position: relative;
  display: flex;
  align-items: center;
  overflow: hidden;
}
.cc-dots {
  position: absolute;
  top: 0;
  right: 0;
  bottom: 0;
  width: 45%;
  background-image: radial-gradient(#c9c3b4 1.2px, transparent 1.2px);
  background-size: 18px 18px;
  -webkit-mask-image: linear-gradient(to left, black 30%, transparent);
  mask-image: linear-gradient(to left, black 30%, transparent);
}
.cc-cover-inner {
  position: relative;
  max-width: 44rem;
}
.cc-cover-inner :deep(h1) {
  font-size: 4rem;
  line-height: 1.02;
  color: var(--cc-blue);
  margin-bottom: 1.2rem !important;
}
.cc-cover-inner :deep(h1 + p) {
  font-size: 1.35rem;
  color: var(--cc-muted);
  margin: 0;
}
.cc-cover-inner :deep(.meta) {
  margin-top: 2.5rem;
  line-height: 1.6;
  font-size: 0.85rem;
  color: var(--cc-muted);
}
.cc-cover-bottom {
  position: absolute;
  left: 3.5rem;
  right: 3.5rem;
  bottom: 1.4rem;
  font-size: 0.72rem;
  color: var(--cc-muted);
}
.cc-cover-bottom :deep(p) {
  margin: 0;
}
.cc-cover-inner :deep(.meta strong) {
  color: var(--cc-ink);
}
</style>
