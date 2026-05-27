<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getAnomalies } from '@/api/record'

const router = useRouter()
const records = ref([])
const loading = ref(false)

async function fetchAnomalies() {
  loading.value = true
  try {
    const { data } = await getAnomalies()
    records.value = data
  } finally {
    loading.value = false
  }
}

function goDetail(row) {
  router.push(`/plot/${row.plot_id}`)
}

onMounted(fetchAnomalies)
</script>

<template>
  <div>
    <h2 style="margin-bottom: 20px">异常筛选</h2>

    <el-table :data="records" v-loading="loading" stripe @row-click="goDetail" style="cursor: pointer">
      <el-table-column prop="plot_name" label="地块" width="120" />
      <el-table-column prop="batch_name" label="批次" width="150" />
      <el-table-column prop="variety" label="品种" width="120" />
      <el-table-column prop="season" label="季节" width="80" />
      <el-table-column prop="year" label="年份" width="80" />
      <el-table-column prop="sowing_date" label="播种日期" width="120" />
      <el-table-column prop="anomaly_desc" label="异常描述" show-overflow-tooltip />
      <el-table-column prop="yield_amount" label="产量(kg)" width="100" />
      <el-table-column prop="notes" label="备注" show-overflow-tooltip />
    </el-table>

    <el-empty v-if="!loading && records.length === 0" description="暂无异常记录" />
  </div>
</template>
