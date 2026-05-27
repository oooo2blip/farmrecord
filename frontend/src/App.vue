<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()
const menuItems = [
  { index: '/', label: '地块管理' },
  { index: '/history', label: '季节历史' },
  { index: '/compare', label: '产量对比' },
  { index: '/anomalies', label: '异常筛选' },
  { index: '/costs', label: '成本管理' },
  { index: '/export', label: '导出总结' },
]

function handleSelect(index) {
  router.push(index)
}
</script>

<template>
  <el-container style="height: 100vh">
    <el-aside width="180px" style="background: #304156">
      <div style="padding: 16px; color: #fff; font-size: 16px; font-weight: bold; text-align: center; border-bottom: 1px solid #3d4d5e">
        种植记录系统
      </div>
      <el-menu
        :default-active="$route.path"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409eff"
        @select="handleSelect"
      >
        <el-menu-item v-for="item in menuItems" :key="item.index" :index="item.index">
          {{ item.label }}
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-main style="padding: 20px; background: #f5f7fa">
      <router-view />
    </el-main>
  </el-container>
</template>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
</style>
