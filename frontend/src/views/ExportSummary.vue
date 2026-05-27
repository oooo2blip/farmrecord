<script setup>
import { ref, onMounted } from 'vue'
import { getPlots } from '@/api/plot'
import { exportSummary } from '@/api/cost'

const plots = ref([])
const plotId = ref(null)
const year = ref(new Date().getFullYear())
const format = ref('xlsx')

async function fetchPlots() {
  const { data } = await getPlots()
  plots.value = data
}

function doExport() {
  const params = { format: format.value }
  if (plotId.value) params.plot_id = plotId.value
  if (year.value) params.year = year.value
  exportSummary(params)
}

onMounted(fetchPlots)
</script>

<template>
  <div>
    <h2 style="margin-bottom: 20px">导出种植总结</h2>

    <el-form label-width="100px" style="max-width: 500px">
      <el-form-item label="地块">
        <el-select v-model="plotId" placeholder="全部地块" clearable>
          <el-option v-for="p in plots" :key="p.id" :label="p.name" :value="p.id" />
        </el-select>
      </el-form-item>
      <el-form-item label="年份">
        <el-input-number v-model="year" :min="2000" :max="2100" />
      </el-form-item>
      <el-form-item label="导出格式">
        <el-radio-group v-model="format">
          <el-radio value="xlsx">Excel (.xlsx)</el-radio>
          <el-radio value="csv">CSV (.csv)</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="doExport">导出</el-button>
      </el-form-item>
    </el-form>

    <el-alert
      title="导出说明"
      description="导出文件将包含选定条件下所有种植记录的汇总信息，包括地块、品种、播种/收获日期、产量、成本、活动次数和异常标记等。"
      type="info"
      :closable="false"
      style="margin-top: 20px; max-width: 500px"
    />
  </div>
</template>
