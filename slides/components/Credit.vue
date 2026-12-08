<script setup lang="ts">
// Attribution line for slides adapted from CC BY 4.0 lessons.
// Usage: <Credit src="coderefinery" />
const props = defineProps<{ src: 'coderefinery' | 'aalto' | 'better' | 'turing' }>()

const sources = {
  coderefinery: 'CodeRefinery, “Reproducible research: Recording dependencies”',
  aalto: 'Aalto Scientific Computing & CodeRefinery, “Python for Scientific Computing: Dependency management”',
  better: 'Carpentries Incubator, “Building Better Research Software”',
  turing: 'The Turing Way Community, “Package management systems”',
}
</script>

<template>
  <div class="absolute left-10 right-10 opacity-50" style="bottom: 46px; font-size: 10px">
    Adapted from {{ sources[props.src] }} · CC BY 4.0
  </div>
</template>
