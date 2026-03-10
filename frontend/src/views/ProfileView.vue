<script setup lang="ts">
import { ref, onMounted } from 'vue'

interface UserProfile {
  username: string
  email: string
  role: string
  createdAt: string
  lastLogin: string
}

const profile = ref<UserProfile | null>(null)
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    const token = localStorage.getItem('token')
    const response = await fetch('/api/user/profile', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    })
    const data = await response.json()
    if (data.code === 0) {
      profile.value = data.data
    } else {
      error.value = data.message || '加载失败'
    }
  } catch {
    error.value = '网络错误，无法加载用户信息'
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="profile-page">
    <h2 class="page-title">用户信息</h2>

    <div v-if="loading" class="loading-text">加载中...</div>
    <div v-else-if="error" class="error-text">{{ error }}</div>

    <div v-else-if="profile" class="profile-card">
      <div class="avatar">
        <span>{{ profile.username.charAt(0).toUpperCase() }}</span>
      </div>
      <div class="info-grid">
        <div class="info-item">
          <label>用户名</label>
          <span>{{ profile.username }}</span>
        </div>
        <div class="info-item">
          <label>邮箱</label>
          <span>{{ profile.email }}</span>
        </div>
        <div class="info-item">
          <label>角色</label>
          <span>{{ profile.role }}</span>
        </div>
        <div class="info-item">
          <label>注册时间</label>
          <span>{{ profile.createdAt }}</span>
        </div>
        <div class="info-item">
          <label>上次登录</label>
          <span>{{ profile.lastLogin }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.profile-page {
  max-width: 600px;
}

.page-title {
  font-size: 20px;
  color: #333;
  margin-bottom: 24px;
  font-weight: 600;
}

.loading-text,
.error-text {
  text-align: center;
  padding: 40px;
  color: #999;
  font-size: 14px;
}

.error-text {
  color: #991b1b;
}

.profile-card {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  padding: 32px;
}

.avatar {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 24px;
}

.avatar span {
  font-size: 28px;
  color: #fff;
  font-weight: 700;
}

.info-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.info-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f3f4f6;
}

.info-item:last-child {
  border-bottom: none;
}

.info-item label {
  font-size: 13px;
  color: #999;
  font-weight: 500;
}

.info-item span {
  font-size: 14px;
  color: #333;
  font-weight: 500;
}
</style>
