<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getPlot } from '@/api/plot'
import { getRecords, deleteRecord, getActivities, createActivity, deleteActivity } from '@/api/record'
import { ACTIVITY_TYPE_MAP, ACTIVITY_TYPES } from '@/utils/constants'

const route = useRoute()
const router = useRouter()
const plot = ref(null)
const records = ref([])
const loading = ref(false)

const activityDialogVisible = ref(false)
const currentRecordId = ref(null)
const activityForm = ref({ activity_type: '', activity_date: '', description: '', dosage: '', weather: '', notes: '' })

async function fetchData() {
  loading.value = true
  try {
    const [plotRes, recordsRes] = await Promise.all([
      getPlot(route.params.id),
      getRecords({ plot_id: route.params.id }),
    ])
    plot.value = plotRes.data
    const recordList = recordsRes.data
    for (const r of recordList) {
      const { data } = await getActivities(r.id)
      r.activities = data
    }
    records.value = recordList
  } finally {
    loading.value = false
  }
}

function goNewRecord() {
  router.push(`/record/new?plot_id=${route.params.id}`)
}

function goEditRecord(record) {
  router.push(`/record/${record.id}/edit`)
}

async function handleDeleteRecord(record) {
  try {
    await ElMessageBox.confirm('确定删除此种植记录？', '确认', { type: 'warning' })
    await deleteRecord(record.id)
    ElMessage.success('删除成功')
    fetchData()
  } catch {}
}

function openActivityDialog(recordId) {
  currentRecordId.value = recordId
  activityForm.value = { activity_type: '', activity_date: '', description: '', dosage: '', weather: '', notes: '' }
  activityDialogVisible.value = true
}

async function submitActivity() {
  if (!activityForm.value.activity_type || !activityForm.value.activity_date) {
    ElMessage.warning('请填写活动类型和日期')
    return
  }
  await createActivity(currentRecordId.value, activityForm.value)
  ElMessage.success('添加成功')
  activityDialogVisible.value = false
  fetchData()
}

async function handleDeleteActivity(id) {
  await deleteActivity(id)
  ElMessage.success('删除成功')
  fetchData()
}

function getActivityColor(type) {
  const colors = { fertilize: '#67c23a', irrigate: '#409eff', pest: '#e6a23c', weather: '#909399', other: '#606266' }
  return colors[type] || '#606266'
}

onMounted(fetchData)
</script>

<template>
  <div v-loading="loading">
    <el-page-header @back="router.push('/')">
      <template #content>
        <span style="font-size: 18px; font-weight: bold">{{ plot?.name }}</span>
      </template>
    </el-page-header>

    <el-descriptions v-if="plot" :column="3" border style="margin: 20px 0">
      <el-descriptions-item label="面积">{{ plot.area ? plot.area + ' 亩' : '-' }}</el-descriptions-item>
      <el-descriptions-item label="位置">{{ plot.location || '-' }}</el-descriptions-item>
      <el-descriptions-item label="土壤类型">{{ plot.soil_type || '-' }}</el-descriptions-item>
      <el-descriptions-item label="备注" :span="3">{{ plot.notes || '-' }}</el-descriptions-item>
    </el-descriptions>

    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px">
      <h3>种植记录</h3>
      <el-button type="primary" @click="goNewRecord">新建种植记录</el-button>
    </div>

    <el-empty v-if="records.length === 0" description="暂无种植记录" />

    <el-card v-for="record in records" :key="record.id" style="margin-bottom: 16px">
      <template #header>
        <div style="display: flex; justify-content: space-between; align-items: center">
          <div>
            <strong>{{ record.batch_name || '未命名批次' }}</strong>
            <el-tag size="small" style="margin-left: 8px">{{ record.variety || '-' }}</el-tag>
            <el-tag v-if="record.is_anomaly" type="danger" size="small" style="margin-left: 8px">异常</el-tag>
          </div>
          <div>
            <el-button size="small" @click="openActivityDialog(record.id)">添加活动</el-button>
            <el-button size="small" @click="goEditRecord(record)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDeleteRecord(record)">删除</el-button>
          </div>
        </div>
      </template>

      <el-descriptions :column="4" size="small">
        <el-descriptions-item label="播种">{{ record.sowing_date || '-' }}</el-descriptions-item>
        <el-descriptions-item label="收获">{{ record.harvest_date || '-' }}</el-descriptions-item>
        <el-descriptions-item label="季节">{{ record.season || '-' }} {{ record.year || '' }}</el-descriptions-item>
        <el-descriptions-item label="产量">{{ record.yield_amount ? record.yield_amount + ' kg' : '-' }}</el-descriptions-item>
      </el-descriptions>

      <div v-if="record.activities && record.activities.length" style="margin-top: 16px">
        <h4 style="margin-bottom: 8px">农事活动时间线</h4>
        <el-timeline>
          <el-timeline-item
            v-for="act in record.activities"
            :key="act.id"
            :timestamp="act.activity_date"
            :color="getActivityColor(act.activity_type)"
            placement="top"
          >
            <div style="display: flex; justify-content: space-between; align-items: flex-start">
              <div>
                <el-tag size="small" :color="getActivityColor(act.activity_type)" style="color: #fff">
                  {{ ACTIVITY_TYPE_MAP[act.activity_type] || act.activity_type }}
                </el-tag>
                <span style="margin-left: 8px">{{ act.description || '' }}</span>
                <span v-if="act.dosage" style="margin-left: 8px; color: #909399">用量: {{ act.dosage }}</span>
                <span v-if="act.weather" style="margin-left: 8px; color: #909399">天气: {{ act.weather }}</span>
              </div>
              <el-button size="small" type="danger" link @click="handleDeleteActivity(act.id)">删除</el-button>
            </div>
          </el-timeline-item>
        </el-timeline>
      </div>
    </el-card>

    <el-dialog v-model="activityDialogVisible" title="添加农事活动" width="500px">
      <el-form :model="activityForm" label-width="80px">
        <el-form-item label="类型" required>
          <el-select v-model="activityForm.activity_type" placeholder="选择活动类型">
            <el-option v-for="t in ACTIVITY_TYPES" :key="t.value" :label="t.label" :value="t.value" />
          </el-select>
        </el-form-item>
        <el-form-item label="日期" required>
          <el-date-picker v-model="activityForm.activity_date" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="activityForm.description" placeholder="活动描述" />
        </el-form-item>
        <el-form-item label="用量">
          <el-input v-model="activityForm.dosage" placeholder="如：尿素50kg/亩" />
        </el-form-item>
        <el-form-item label="天气">
          <el-input v-model="activityForm.weather" placeholder="天气备注" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="activityForm.notes" type="textarea" :rows="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="activityDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitActivity">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>
