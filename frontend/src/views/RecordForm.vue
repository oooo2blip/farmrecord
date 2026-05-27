<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getPlots } from '@/api/plot'
import { getRecord, createRecord, updateRecord } from '@/api/record'
import { SEASONS } from '@/utils/constants'

const route = useRoute()
const router = useRouter()
const isEdit = computed(() => route.name === 'RecordEdit')
const plots = ref([])
const form = ref({
  plot_id: null,
  batch_name: '',
  variety: '',
  sowing_date: '',
  harvest_date: '',
  season: '',
  year: new Date().getFullYear(),
  soil_condition: '',
  yield_amount: null,
  yield_per_mu: null,
  status: 'active',
  is_anomaly: 0,
  anomaly_desc: '',
  notes: '',
})

async function fetchPlots() {
  const { data } = await getPlots()
  plots.value = data
}

async function fetchRecord() {
  if (isEdit.value) {
    const { data } = await getRecord(route.params.id)
    form.value = { ...data }
  }
}

async function handleSubmit() {
  if (!form.value.plot_id) {
    ElMessage.warning('请选择地块')
    return
  }
  try {
    if (isEdit.value) {
      await updateRecord(route.params.id, form.value)
      ElMessage.success('更新成功')
    } else {
      await createRecord(form.value)
      ElMessage.success('创建成功')
    }
    router.back()
  } catch (e) {
    ElMessage.error('操作失败')
  }
}

onMounted(() => {
  fetchPlots()
  fetchRecord()
  if (route.query.plot_id) {
    form.value.plot_id = Number(route.query.plot_id)
  }
})
</script>

<template>
  <div>
    <el-page-header @back="router.back()">
      <template #content>{{ isEdit ? '编辑种植记录' : '新建种植记录' }}</template>
    </el-page-header>

    <el-form :model="form" label-width="100px" style="max-width: 700px; margin-top: 20px">
      <el-divider content-position="left">基本信息</el-divider>

      <el-form-item label="所属地块" required>
        <el-select v-model="form.plot_id" placeholder="选择地块" :disabled="isEdit">
          <el-option v-for="p in plots" :key="p.id" :label="p.name" :value="p.id" />
        </el-select>
      </el-form-item>
      <el-form-item label="批次名称">
        <el-input v-model="form.batch_name" placeholder="如：2026春玉米" />
      </el-form-item>
      <el-form-item label="品种">
        <el-input v-model="form.variety" placeholder="作物品种" />
      </el-form-item>

      <el-divider content-position="left">种植时间</el-divider>

      <el-form-item label="播种日期">
        <el-date-picker v-model="form.sowing_date" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" />
      </el-form-item>
      <el-form-item label="收获日期">
        <el-date-picker v-model="form.harvest_date" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" />
      </el-form-item>
      <el-form-item label="季节">
        <el-select v-model="form.season" placeholder="选择季节">
          <el-option v-for="s in SEASONS" :key="s.value" :label="s.label" :value="s.value" />
        </el-select>
      </el-form-item>
      <el-form-item label="年份">
        <el-input-number v-model="form.year" :min="2000" :max="2100" />
      </el-form-item>

      <el-divider content-position="left">土壤与产量</el-divider>

      <el-form-item label="土壤情况">
        <el-input v-model="form.soil_condition" type="textarea" :rows="2" placeholder="描述当前土壤状况" />
      </el-form-item>
      <el-form-item label="产量(kg)">
        <el-input-number v-model="form.yield_amount" :min="0" :precision="1" />
      </el-form-item>
      <el-form-item label="亩产(kg/亩)">
        <el-input-number v-model="form.yield_per_mu" :min="0" :precision="1" />
      </el-form-item>

      <el-divider content-position="left">异常标记</el-divider>

      <el-form-item label="是否异常">
        <el-switch v-model="form.is_anomaly" :active-value="1" :inactive-value="0" />
      </el-form-item>
      <el-form-item v-if="form.is_anomaly" label="异常描述">
        <el-input v-model="form.anomaly_desc" type="textarea" :rows="2" placeholder="描述异常情况" />
      </el-form-item>

      <el-form-item label="备注">
        <el-input v-model="form.notes" type="textarea" :rows="2" />
      </el-form-item>

      <el-form-item>
        <el-button type="primary" @click="handleSubmit">{{ isEdit ? '保存' : '创建' }}</el-button>
        <el-button @click="router.back()">取消</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>
