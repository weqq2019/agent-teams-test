<script setup lang="ts">
import { ref, onMounted } from 'vue'

interface StatCard {
  label: string
  value: number | string
  color: string
}

const stats = ref<StatCard[]>([
  { label: '总产品数', value: '--', color: '#667eea' },
  { label: '今日新增', value: '--', color: '#22c55e' },
  { label: '待审核', value: '--', color: '#f59e0b' },
  { label: '在线用户', value: '--', color: '#764ba2' }
])

onMounted(async () => {
  try {
    const response = await fetch('/api/dashboard/stats')
    const data = await response.json()
    if (data.code === 0) {
      stats.value = [
        { label: '总产品数', value: data.data.totalProducts ?? 0, color: '#667eea' },
        { label: '今日新增', value: data.data.todayNew ?? 0, color: '#22c55e' },
        { label: '待审核', value: data.data.pendingReview ?? 0, color: '#f59e0b' },
        { label: '在线用户', value: data.data.onlineUsers ?? 0, color: '#764ba2' }
      ]
    }
  } catch {
    // API not available, keep placeholder values
  }
})
</script>

<template>
  <div class="dashboard">
    <h2 class="page-title">仪表盘</h2>
    <div class="stats-grid">
      <div
        v-for="(card, index) in stats"
        :key="index"
        class="stat-card"
      >
        <div class="stat-color-bar" :style="{ background: card.color }"></div>
        <div class="stat-body">
          <p class="stat-label">{{ card.label }}</p>
          <p class="stat-value" :style="{ color: card.color }">{{ card.value }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard {
  max-width: 1000px;
}

.page-title {
  font-size: 20px;
  color: #333;
  margin-bottom: 24px;
  font-weight: 600;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  overflow: hidden;
  transition: transform 0.2s;
}

.stat-card:hover {
  transform: translateY(-2px);
}

.stat-color-bar {
  height: 4px;
}

.stat-body {
  padding: 20px 24px;
}

.stat-label {
  font-size: 13px;
  color: #999;
  margin-bottom: 8px;
}

.stat-value {
  font-size: 32px;
  font-weight: 700;
}
</style>
