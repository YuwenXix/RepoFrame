export async function checkHealth(): Promise<string> {
  try {
    const response = await fetch('/api/health')
    if (response.ok && (await response.json()).status === 'ok') {
      return '前后端已连通'
    }
  } catch {
    // 网络错误或非 JSON 响应也视为失败。
  }
  return '连接失败，请检查服务日志后刷新'
}
