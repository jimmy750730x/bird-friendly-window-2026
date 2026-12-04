"""
從印刷級高解析原圖 (CMYK) 轉為 RGB，精準裁切並以邊緣 Flood-fill 方式去背，
產出網頁用輕量高畫質 PNG 素材：
- bird-barbet.png (五色鳥)
- bird-dove.png (飛翔的斑鳩)
- bird-magpie.png (台灣藍鵲)
- logo-forest.png (農業部林業及自然保育署)
- logo-wbst.png (社團法人台北市野鳥學會)
"""
import os
from collections import deque
from PIL import Image

Image.MAX_IMAGE_PIXELS = None

SRC_PATH = r"D:\Jimmy\Project\0902窗貼說明_工作區域 1 複本.jpg"
OUT_DIR = r"D:\Jimmy\Project\birdFriendlyWindowVue\public\images"
os.makedirs(OUT_DIR, exist_ok=True)


def flood_fill_transparent(img_rgba, threshold=242):
    """從圖片四個邊緣執行 BFS flood-fill，只將外圍白色背景變透明，保護鳥羽內部的白色！"""
    w, h = img_rgba.size
    pixels = img_rgba.load()
    visited = [[False] * w for _ in range(h)]
    q = deque()

    def is_bg(r, g, b):
        return r >= threshold and g >= threshold and b >= threshold

    # 將四邊符合背景白色的像素加入佇列
    for x in range(w):
        for y in (0, h - 1):
            r, g, b, a = pixels[x, y]
            if is_bg(r, g, b):
                visited[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if not visited[y][x]:
                r, g, b, a = pixels[x, y]
                if is_bg(r, g, b):
                    visited[y][x] = True
                    q.append((x, y))

    while q:
        cx, cy = q.popleft()
        pixels[cx, cy] = (255, 255, 255, 0)
        for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
            if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                r, g, b, a = pixels[nx, ny]
                if is_bg(r, g, b):
                    visited[ny][nx] = True
                    q.append((nx, ny))

    # 針對抗鋸齒邊緣做柔和羽化
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            r, g, b, a = pixels[x, y]
            if a > 0 and r > 225 and g > 225 and b > 225:
                # 檢查是否鄰近透明像素
                if any(pixels[nx, ny][3] == 0 for nx, ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1))):
                    avg = (r + g + b) // 3
                    new_a = max(0, min(255, int((255 - avg) * 6)))
                    pixels[x, y] = (r, g, b, new_a)

    # 自動裁切掉多餘的透明邊緣
    bbox = img_rgba.getbbox()
    if bbox:
        img_rgba = img_rgba.crop(bbox)
    return img_rgba


def make_logo_transparent(img_rgba, threshold=235):
    """黑白/單色 Logo 直接將所有白色區域轉透明（包含字體與圓環內部白色）。"""
    w, h = img_rgba.size
    pixels = img_rgba.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            lum = int(0.299 * r + 0.587 * g + 0.114 * b)
            if lum >= threshold:
                pixels[x, y] = (r, g, b, 0)
            elif lum >= 190:
                alpha = int((threshold - lum) / (threshold - 190) * 255)
                pixels[x, y] = (r, g, b, max(0, min(255, alpha)))
    bbox = img_rgba.getbbox()
    if bbox:
        img_rgba = img_rgba.crop(bbox)
    return img_rgba


def main():
    print("正在載入高解析印刷原圖並轉換為 RGB...")
    with Image.open(SRC_PATH) as im:
        rgb = im.convert("RGB")
        W, H = rgb.size
        print(f"原圖尺寸: {W} x {H}")

        # (檔名, x1%, y1%, x2%, y2%, 目標最大寬度, 去背模式)
        crops = [
            ("bird-barbet.png", 0.060, 0.205, 0.115, 0.318, 420, "flood"),
            ("bird-dove.png",   0.386, 0.132, 0.490, 0.245, 520, "flood"),
            ("bird-magpie.png", 0.892, 0.072, 0.999, 0.298, 560, "flood"),
            ("logo-forest.png", 0.113, 0.258, 0.242, 0.314, 520, "logo"),
            ("logo-wbst.png",   0.253, 0.265, 0.388, 0.314, 520, "logo"),
        ]

        for filename, x1, y1, x2, y2, max_w, mode in crops:
            box = (int(W * x1), int(H * y1), int(W * x2), int(H * y2))
            cropped = rgb.crop(box)
            # 先縮放到適合網頁的高解析尺寸，加快去背並保持銳利
            scale = min(1.0, max_w / cropped.width)
            resized = cropped.resize(
                (int(cropped.width * scale), int(cropped.height * scale)),
                Image.Resampling.LANCZOS,
            ).convert("RGBA")

            if mode == "flood":
                result = flood_fill_transparent(resized)
            else:
                result = make_logo_transparent(resized)

            out_path = os.path.join(OUT_DIR, filename)
            result.save(out_path, optimize=True)
            print(f"  [OK] {filename}: {result.size} ({os.path.getsize(out_path)//1024} KB)")


if __name__ == "__main__":
    main()
