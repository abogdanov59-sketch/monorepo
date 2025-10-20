<template>
  <main>
    <h1 data-testid="greeting">{{ greeting }}</h1>
    <p>Welcome to the JS Service Bar sample application.</p>
  </main>
</template>

<script lang="ts" setup>
import { computed } from 'vue';

const greeting = computed(() => 'Hello from Vue!');
</script>

<style scoped>
main {
  font-family: system-ui, sans-serif;
  padding: 2rem;
}
</style>
