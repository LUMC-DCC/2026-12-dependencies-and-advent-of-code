<!-- One big sentence. Frontmatter: layout: statement, color: mint | sky | paper -->
<script setup lang="ts">
const props = withDefaults(defineProps<{ color?: string }>(), { color: 'mint' })
</script>

<template>
  <div class="slidev-layout cc-statement" :class="`cc-${props.color}`">
    <div class="cc-statement-body">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.cc-statement {
  display: flex;
  align-items: center;
}
.cc-mint { background: var(--cc-mint); }
.cc-sky { background: var(--cc-sky); }
.cc-paper { background: var(--cc-paper); }

.cc-statement-body {
  max-width: 48rem;
}
.cc-statement-body :deep(h1) {
  font-size: 3.4rem;
  line-height: 1.1;
  color: var(--cc-ink);
}
.cc-statement-body :deep(p) {
  font-size: 1.15rem;
  color: var(--cc-muted);
}
</style>
