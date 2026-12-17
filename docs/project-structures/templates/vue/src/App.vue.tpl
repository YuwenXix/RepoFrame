<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { checkHealth } from './health'

const message = ref('正在连接…')
onMounted(async () => { message.value = await checkHealth() })
</script>

<template>
  <code>GET /api/health</code>
  <h1 role="status">{{ message }}</h1>
</template>
