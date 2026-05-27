<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getPlots, createPlot, updatePlot, deletePlot } from '@/api/plot'

const router = useRouter()
const plots = ref([])
const loading = ref(false)
const dialogVisible = ref(false)
const editingPlot = ref(null)
const form = ref({ name: '', area: null, location: '', soil_type: '', notes: '' })

async function fetchPlots() {
  loading.value = true
  try {
    const { data } = await getPlots()
    plots.value = data
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editingPlot.value = null
  form.value = { name: '', area: null, location: '', soil_type: '', notes: '' }
  dialogVisible.value = true
}

function openEdit(plot) {
  editingPlot.value = plot
  form.value = { ...plot }
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!form.value.name) {
    ElMessage.warning('请输入地块名称')
    return
  }
  try {
    if (editingPlot.value) {
      await updatePlot(editingPlot.value.id, form.value)
      ElMessage.success('更新成功')
    } else {
      await createPlot(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    fetchPlots()
  } catch (e) {
    ElMessage.error('操作失败')
  }
}

async function handleDelete(plot) {
  try {
    await ElMessageBox.confirm(`确定删除地块「${plot.name}」？删除后不可恢复。`, '确认删除', { type: 'warning' })
    await deletePlot(plot.id)
    ElMessage.success('删除成功')
    fetchPlots()
  } catch {}
}

function goDetail(plot) {
  router.push(`/plot/${plot.id}`)
}

onMounted(fetchPlots)
</script>

<template>
  <div>
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px">
      <h2>地块管理</h2>
      <el-button type="primary" @click="openCreate">新建地块</el-button>
    </div>

    <div v-loading="loading" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px">
      <el-card v-for="plot in plots" :key="plot.id" shadow="hover" style="cursor: pointer">
        <template #header>
          <div style="display: flex; justify-content: space-between; align-items: center">
            <span style="font-weight: bold" @click="goDetail(plot)">{{ plot.name }}</span>
            <div>
              <el-button size="small" @click.stop="openEdit(plot)">编辑</el-button>
              <el-button size="small" type="danger" @click.stop="handleDelete(plot)">删除</el-button>
            </div>
          </div>
        </template>
        <div @click="goDetail(plot)">
          <p v-if="plot.area"><strong>面积：</strong>{{ plot.area }} 亩</p>
          <p v-if="plot.location"><strong>位置：</strong>{{ plot.location }}</p>
          <p v-if="plot.soil_type"><strong>土壤：</strong>{{ plot.soil_type }}</p>
          <p v-if="plot.notes"><strong>备注：</strong>{{ plot.notes }}</p>
        </div>
      </el-card>
    </div>

    <el-empty v-if="!loading && plots.length === 0" description="暂无地块，请点击右上角新建" />

    <el-dialog v-model="dialogVisible" :title="editingPlot ? '编辑地块' : '新建地块'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称" required>
          <el-input v-model="form.name" placeholder="如：东区1号田" />
        </el-form-item>
        <el-form-item label="面积(亩)">
          <el-input-number v-model="form.area" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="位置">
          <el-input v-model="form.location" placeholder="位置描述" />
        </el-form-item>
        <el-form-item label="土壤类型">
          <el-input v-model="form.soil_type" placeholder="如：黑土、砂壤土" />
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
