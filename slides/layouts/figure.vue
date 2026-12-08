<!-- A large image on top, text underneath.
     Frontmatter: layout: figure, image: img/lego/42145-p001.jpg (path inside public/), source: "…" -->
<script setup lang="ts">
const props = defineProps<{ image: string; source?: string }>()
const url = import.meta.env.BASE_URL + props.image.replace(/^\//, '')
</script>

<template>
  <div class="slidev-layout cc-figure">
    <div class="cc-figure-image">
      <img :src="url" alt="" />
    </div>
    <div class="cc-figure-text">
      <slot />
      <div v-if="props.source" class="cc-figure-source">{{ props.source }}</div>
    </div>
  </div>
</template>

<style scoped>
.cc-figure {
  display: flex;
  flex-direction: column;
  padding-top: 1.1rem !important;
  padding-bottom: 3.1rem !important;
}
.cc-figure-image {
  flex: 1 1 auto;
  min-height: 0;
  display: flex;
  justify-content: center;
}
.cc-figure-image img {
  height: 100%;
  max-width: 100%;
  object-fit: contain;
  border-radius: 6px;
  box-shadow: 0 1px 3px rgba(22, 32, 46, 0.12);
}
.cc-figure-text {
  flex: 0 0 auto;
  padding-top: 0.9rem;
}
.cc-figure-text :deep(h1) {
  font-size: 1.7rem;
  margin: 0 0 0.25rem 0 !important;
}
.cc-figure-text :deep(p) {
  margin: 0;
  font-size: 1rem;
  color: var(--cc-muted);
}
.cc-figure-source {
  margin-top: 0.4rem;
  font-size: 10px;
  color: var(--cc-muted);
  opacity: 0.8;
}
</style>
