let cachedData = null;

/**
 * 讀取去識別化後的 2026 百家貼貼成果資料
 */
export async function fetchWindowData() {
  if (cachedData) return cachedData;
  const baseUrl = import.meta.env.BASE_URL || './';
  const normalizedBase = baseUrl.endsWith('/') ? baseUrl : `${baseUrl}/`;
  const res = await fetch(`${normalizedBase}data/window_data.json`);
  if (!res.ok) {
    throw new Error(`無法載入成果資料 (HTTP ${res.status})`);
  }
  cachedData = await res.json();
  return cachedData;
}

/**
 * 取得 public/images 下的資源路徑（自動相容子路徑部署）
 */
export function assetPath(relativePath) {
  const baseUrl = import.meta.env.BASE_URL || './';
  const normalizedBase = baseUrl.endsWith('/') ? baseUrl : `${baseUrl}/`;
  return `${normalizedBase}${relativePath.replace(/^\/+/, '')}`;
}
