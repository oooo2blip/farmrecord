<script setup>
import { ref, onMounted } from 'vue'
import { getRecordsBySeason } from '@/api/record'
import { getPlots } from '@/api/plot'
import { SEASONS } from '@/utils/constants'

const records = ref([])
const plots = ref([])
const loading = ref(false)
const year = ref(new Date().getFullYear())
const season = ref('')

async function fetchPlots() {
  const { data } = await getPlots()
  plots.value = data
}

async function fetchRecords() {
  loading.value = true
  try {
    const params = {}
    if (year.value) params.year = year.value
    if (season.value) params.season = season.value
    const { data } = await getRecordsBySeason(params)
    records.value = data
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchPlots()
  fetchRecords()
})
</script>

<template>
  <div>
    <h2 style="margin-bottom: 20px">季节历史</h2>

    <el-form inline style="margin-bottom: 16px">
      <el-form-item label="年份">
        <el-input-number v-model="year" :min="2000" :max="2100" @change="fetchRecords" />
      </el-form-item>
      <el-form-item label="季节">
        <el-select v-model="season" placeholder="全部" clearable @change="fetchRecords">
          <el-option v-for="s in SEASONS" :key="s.value" :label="s.label" :value="s.value" />
        </el-select>
      </el-form-item>
    </el-form>

    <el-table :data="records" v-loading="loading" stripe>
      <el-table-column prop="plot_name" label="地块" width="120" />
      <el-table-column prop="batch_name" label="批次" width="150" />
      <el-table-column prop="variety" label="品种" width="120" />
      <el-table-column prop="season" label="季节" width="80" />
      <el-table-column prop="year" label="年份" width="80" />
      <el-table-column prop="sowing_date" label="播种日期" width="120" />
      <el-table-column prop="harvest_date" label="收获日期" width="120" />
      <el-table-column prop="yield_amount" label="产量(kg)" width="100" />
      <el-table-column prop="yield_per_mu" label="亩产(kg/亩)" width="110" />
      <el-table-column label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.is_anomaly ? 'danger' : 'success'" size="small">
            {{ row.is_anomaly ? '异常' : '正常' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="notes" label="备注" show-overflow-tooltip />
    </el-table>

    <el-empty v-if="!loading && records.length === 0" description="该季节暂无记录" />
  </div>
</template>
