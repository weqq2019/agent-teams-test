<script setup lang="ts">
import { ref, onMounted } from 'vue'

interface Product {
  id: number
  name: string
  category: string
  price: number
  status: string
  createdAt: string
}

const products = ref<Product[]>([])
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    const token = localStorage.getItem('token')
    const response = await fetch('/api/products', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    })
    const data = await response.json()
    if (data.code === 0) {
      products.value = data.data ?? []
    } else {
      error.value = data.message || '加载失败'
    }
  } catch {
    error.value = '网络错误，无法加载产品列表'
  } finally {
    loading.value = false
  }
})

function statusClass(status: string) {
  switch (status) {
    case 'active': return 'status-active'
    case 'pending': return 'status-pending'
    case 'offline': return 'status-offline'
    default: return ''
  }
}

function statusLabel(status: string) {
  switch (status) {
    case 'active': return '在线'
    case 'pending': return '待审核'
    case 'offline': return '已下线'
    default: return status
  }
}
</script>

<template>
  <div class="products">
    <h2 class="page-title">产品列表</h2>

    <div v-if="loading" class="loading-text">加载中...</div>
    <div v-else-if="error" class="error-text">{{ error }}</div>
    <div v-else-if="products.length === 0" class="empty-text">暂无产品数据</div>

    <div v-else class="table-wrapper">
      <table class="product-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>产品名称</th>
            <th>分类</th>
            <th>价格</th>
            <th>状态</th>
            <th>创建时间</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="product in products" :key="product.id">
            <td>{{ product.id }}</td>
            <td>{{ product.name }}</td>
            <td>{{ product.category }}</td>
            <td>{{ product.price.toFixed(2) }}</td>
            <td>
              <span class="status-badge" :class="statusClass(product.status)">
                {{ statusLabel(product.status) }}
              </span>
            </td>
            <td>{{ product.createdAt }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.products {
  max-width: 1000px;
}

.page-title {
  font-size: 20px;
  color: #333;
  margin-bottom: 24px;
  font-weight: 600;
}

.loading-text,
.error-text,
.empty-text {
  text-align: center;
  padding: 40px;
  color: #999;
  font-size: 14px;
}

.error-text {
  color: #991b1b;
}

.table-wrapper {
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  overflow: hidden;
}

.product-table {
  width: 100%;
  border-collapse: collapse;
}

.product-table th {
  background: #f9fafb;
  padding: 14px 16px;
  text-align: left;
  font-size: 13px;
  color: #666;
  font-weight: 600;
  border-bottom: 1px solid #e5e7eb;
}

.product-table td {
  padding: 14px 16px;
  font-size: 14px;
  color: #333;
  border-bottom: 1px solid #f3f4f6;
}

.product-table tbody tr:hover {
  background: #f9fafb;
}

.status-badge {
  display: inline-block;
  padding: 3px 10px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
}

.status-active {
  background: #f0fdf4;
  color: #166534;
}

.status-pending {
  background: #fffbeb;
  color: #92400e;
}

.status-offline {
  background: #f3f4f6;
  color: #6b7280;
}
</style>
