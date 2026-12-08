<!-- Agenda: title on the left, numbered list on the right (::right:: slot).
     List item numbers take the section colours in order. -->
<template>
  <div class="slidev-layout cc-agenda">
    <div class="cc-agenda-left">
      <slot />
    </div>
    <div class="cc-agenda-right">
      <slot name="right" />
    </div>
  </div>
</template>

<style scoped>
.cc-agenda {
  display: grid;
  grid-template-columns: 2fr 3fr;
  gap: 3rem;
  align-items: center;
}
.cc-agenda-left :deep(h1) {
  font-size: 3.4rem;
}
.cc-agenda-right :deep(ol) {
  list-style: none;
  counter-reset: cc;
  padding: 0;
  margin: 0;
}
.cc-agenda-right :deep(li) {
  counter-increment: cc;
  display: grid;
  grid-template-columns: 2.4rem 1fr auto;
  align-items: center;
  gap: 0.9rem;
  padding: 0.7rem 0;
  border-bottom: 1px solid var(--cc-rule);
  font-size: 1.15rem;
}
.cc-agenda-right :deep(li)::before {
  content: counter(cc);
  width: 2rem;
  height: 2rem;
  border-radius: 999px;
  display: grid;
  place-items: center;
  border: 1.5px solid var(--cc-ink);
  color: var(--cc-ink);
  font-weight: 500;
  font-size: 0.9rem;
}
.cc-agenda-right :deep(li em) {
  font-style: normal;
  font-size: 0.85rem;
  color: var(--cc-muted);
  font-variant-numeric: tabular-nums;
}
</style>
