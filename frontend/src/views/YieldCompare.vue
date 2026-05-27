<script setup>
import { ref, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { BarChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import { getRecords, compareRecords } from '@/api/record'

use([CanvasRenderer, BarChart, GridComponent, TooltipComponent, LegendComponent])

const allRecords = ref([])
const selectedIds = ref([])
const compareData = ref([])
const loading = ref(false)

const chartOption = ref(null)

async function fetchRecords() {
  const { data } = await getRecords({})
  allRecords.value = data
}

async function doCompare() {
  if (selectedIds.value.length < 2) {
    return
  }
  loading.value = true
  try {
    const { data } = await compareRecords(selectedIds.value)
    compareData.value = data
    buildChart(data)
  } finally {
    loading.value = false
  }
}

function buildChart(data) {
  const labels = data.map(d => d.batch_name || `记录#${d.id}`)
  const yields = data.map(d => d.yield_amount || 0)
  const perMu = data.map(d => d.yield_per_mu || 0)

  chartOption.value = {
    tooltip: { trigger: 'axis' },
    legend: { data: ['总产量(kg)', '亩产(kg/亩)'] },
    xAxis: { type: 'category', data: labels },
    yAxis: { type: 'value' },
    series: [
      { name: '总产量(kg)', type: 'bar', data: yields },
      { name: '亩产(kg/亩)', type: 'bar', data: perMu },
    ],
  }
}

onMounted(fetchRecords)
</script>

<template>
  <div>
    <h2 style="margin-bottom: 20px">产量对比</h2>

    <el-form inline style="margin-bottom: 16px">
      <el-form-item label="选择批次(至少2个)">
        <el-select v-model="selectedIds" multiple placeholder="选择要对比的种植记录" style="width: 400px">
          <el-option
            v-for="r in allRecords"
            :key="r.id"
            :label="`${r.plot_name} - ${r.batch_name || r.variety || '记录#' + r.id}`"
            :value="r.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="doCompare" :disabled="selectedIds.length < 2">开始对比</el-button>
      </el-form-item>
    </el-form>

    <div v-if="chartOption" style="margin-top: 20px">
      <v-chart :option="chartOption" style="height: 400px; width: 100%" />
    </div>

    <el-table v-if="compareData.length" :data="compareData" stripe style="margin-top: 20px">
      <el-table-column prop="plot_name" label="地块" width="120" />
      <el-table-column prop="batch_name" label="批次" width="150" />
      <el-table-column prop="variety" label="品种" width="120" />
      <el-table-column prop="season" label="季节" width="80" />
      <el-table-column prop="year" label="年份" width="80" />
      <el-table-column prop="yield_amount" label="总产量(kg)" width="110" />
      <el-table-column prop="yield_per_mu" label="亩产(kg/亩)" width="110" />
      <el-table-column prop="sowing_date" label="播种日期" width="120" />
      <el-table-column prop="harvest_date" label="收获日期" width="120" />
    </el-table>

    <el-empty v-if="!chartOption && !loading" description="请选择至少2个种植批次进行产量对比" />
  </div>
</template>
