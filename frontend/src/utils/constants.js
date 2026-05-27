export const SEASONS = [
  { label: '春', value: '春' },
  { label: '夏', value: '夏' },
  { label: '秋', value: '秋' },
  { label: '冬', value: '冬' },
]

export const ACTIVITY_TYPES = [
  { label: '施肥', value: 'fertilize' },
  { label: '灌溉', value: 'irrigate' },
  { label: '病虫害处理', value: 'pest' },
  { label: '天气记录', value: 'weather' },
  { label: '其他', value: 'other' },
]

export const COST_TYPES = [
  { label: '人工', value: 'labor' },
  { label: '耗材', value: 'material' },
  { label: '设备', value: 'equipment' },
  { label: '其他', value: 'other' },
]

export const ACTIVITY_TYPE_MAP = Object.fromEntries(ACTIVITY_TYPES.map(a => [a.value, a.label]))
export const COST_TYPE_MAP = Object.fromEntries(COST_TYPES.map(c => [c.value, c.label]))
