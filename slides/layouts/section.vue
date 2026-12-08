<!-- Section divider: full-bleed colour, big number, serif title.
     Frontmatter: layout: section, color: blue | green | teal | plum, number: "02" -->
<script setup lang="ts">
const props = withDefaults(defineProps<{ color?: string; number?: string }>(), {
  color: 'blue',
  number: '',
})
</script>

<template>
  <div class="slidev-layout cc-section" :class="`cc-${props.color}`">
    <div class="cc-section-number" v-if="props.number">{{ props.number }}</div>
    <div class="cc-section-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.cc-section {
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  color: #fff;
  padding-bottom: 4.5rem !important;
}
.cc-blue { background: var(--cc-blue); }
.cc-green { background: var(--cc-green); }
.cc-teal { background: var(--cc-teal); }
.cc-plum { background: var(--cc-plum); }

.cc-section-number {
  font-family: 'DM Serif Display', Georgia, serif;
  font-size: 7rem;
  line-height: 1;
  color: transparent;
  -webkit-text-stroke: 1.5px rgba(255, 255, 255, 0.55);
  margin-bottom: 1rem;
}
.cc-section-body :deep(h1) {
  color: #fff;
  font-size: 3.6rem;
  margin-bottom: 0.6rem !important;
}
.cc-section-body :deep(p) {
  color: rgba(255, 255, 255, 0.78);
  font-size: 1.25rem;
  margin: 0;
  max-width: 40rem;
}
</style>
