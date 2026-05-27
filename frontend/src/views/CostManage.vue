<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getRecords } from '@/api/record'
import { getCosts, createCost, deleteCost, getCostSummary } from '@/api/cost'
import { COST_TYPES, COST_TYPE_MAP } from '@/utils/constants'

const records = ref([])
const selectedRecordId = ref(null)
const costs = ref([])
const summary = ref(null)
const loading = ref(false)
const dialogVisible = ref(false)
const form = ref({ cost_type: '', item_name: '', quantity: null, unit: '', unit_price: null, total_price: null, cost_date: '', notes: '' })

async function fetchRecords() {
  const { data } = await getRecords({})
  records.value = data
}

async function fetchCosts() {
  if (!selectedRecordId.value) return
  loading.value = true
  try {
    const [costsRes, summaryRes] = await Promise.all([
      getCosts(selectedRecordId.value),
      getCostSummary({ record_id: selectedRecordId.value }),
    ])
    costs.value = costsRes.data
    summary.value = summaryRes.data
  } finally {
    loading.value = false
  }
}

function openAdd() {
  if (!selectedRecordId.value) {
    ElMessage.warning('请先选择种植记录')
    return
  }
  form.value = { cost_type: '', item_name: '', quantity: null, unit: '', unit_price: null, total_price: null, cost_date: '', notes: '' }
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!form.value.cost_type) {
    ElMessage.warning('请选择成本类型')
    return
  }
  await createCost(selectedRecordId.value, form.value)
  ElMessage.success('添加成功')
  dialogVisible.value = false
  fetchCosts()
}

async function handleDelete(row) {
  try {
    await ElMessageBox.confirm('确定删除此成本记录？', '确认', { type: 'warning' })
    await deleteCost(row.id)
    ElMessage.success('删除成功')
    fetchCosts()
  } catch {}
}

onMounted(fetchRecords)
</script>

<template>
  <div>
    <h2 style="margin-bottom: 20px">成本管理</h2>

    <el-form inline style="margin-bottom: 16px">
      <el-form-item label="种植记录">
        <el-select v-model="selectedRecordId" placeholder="选择种植记录" filterable style="width: 300px" @change="fetchCosts">
          <el-option
            v-for="r in records"
            :key="r.id"
            :label="`${r.plot_name} - ${r.batch_name || r.variety || '记录#' + r.id}`"
            :value="r.id"
          />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="openAdd">添加成本</el-button>
      </el-form-item>
    </el-form>

    <el-descriptions v-if="summary" :column="5" border style="margin-bottom: 16px">
      <el-descriptions-item label="人工">{{ summary.labor.toFixed(2) }} 元</el-descriptions-item>
      <el-descriptions-item label="耗材">{{ summary.material.toFixed(2) }} 元</el-descriptions-item>
      <el-descriptions-item label="设备">{{ summary.equipment.toFixed(2) }} 元</el-descriptions-item>
      <el-descriptions-item label="其他">{{ summary.other.toFixed(2) }} 元</el-descriptions-item>
      <el-descriptions-item label="总计"><strong>{{ summary.total.toFixed(2) }} 元</strong></el-descriptions-item>
    </el-descriptions>

    <el-table :data="costs" v-loading="loading" stripe>
      <el-table-column label="类型" width="100">
        <template #default="{ row }">{{ COST_TYPE_MAP[row.cost_type] || row.cost_type }}</template>
      </el-table-column>
      <el-table-column prop="item_name" label="项目" width="150" />
      <el-table-column prop="quantity" label="数量" width="80" />
      <el-table-column prop="unit" label="单位" width="80" />
      <el-table-column prop="unit_price" label="单价(元)" width="100" />
      <el-table-column prop="total_price" label="总价(元)" width="100" />
      <el-table-column prop="cost_date" label="日期" width="120" />
      <el-table-column prop="notes" label="备注" show-overflow-tooltip />
      <el-table-column label="操作" width="80">
        <template #default="{ row }">
          <el-button type="danger" size="small" link @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-empty v-if="!loading && selectedRecordId && costs.length === 0" description="暂无成本记录" />

    <el-dialog v-model="dialogVisible" title="添加成本" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="类型" required>
          <el-select v-model="form.cost_type" placeholder="选择成本类型">
            <el-option v-for="t in COST_TYPES" :key="t.value" :label="t.label" :value="t.value" />
          </el-select>
        </el-form-item>
        <el-form-item label="项目名称">
          <el-input v-model="form.item_name" placeholder="如：尿素、人工除草" />
        </el-form-item>
        <el-form-item label="数量">
          <el-input-number v-model="form.quantity" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="单位">
          <el-input v-model="form.unit" placeholder="如：kg、人天、袋" />
        </el-form-item>
        <el-form-item label="单价(元)">
          <el-input-number v-model="form.unit_price" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="总价(元)">
          <el-input-number v-model="form.total_price" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="日期">
          <el-date-picker v-model="form.cost_date" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="form.notes" type="textarea" :rows="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>
