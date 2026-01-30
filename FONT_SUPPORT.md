# 🐳 Docker 中文字体支持说明

## 问题说明

Docker容器默认不包含中文字体，导致GUI界面中的中文显示为乱码。

## 解决方案

已在Dockerfile中添加 `fonts-wqy-zenhei` 中文字体包。

### 添加的字体

- **WenQuanYi Zen Hei** (文泉驿正黑) - 默认中文字体
- **WenQuanYi Zen Hei Sharp** (文泉驿点阵正黑)
- **WenQuanYi Zen Hei Mono** (文泉驿等宽正黑)

## 字体信息

- 字体文件大小: 约 17MB
- 安装位置: `/usr/share/fonts/truetype/wqy/`
- 字体格式: TTC (TrueType Collection)

## 验证方法

### 方法1: 在运行中的容器中检查

```bash
# 列出所有中文字体
docker exec tchmaterial-parser fc-list :lang=zh

# 检查tkinter识别的字体
docker exec tchmaterial-parser python3 -c \
  "import tkinter.font as tkfont; \
  import tkinter as tk; \
  root = tk.Tk(); \
  families = [f for f in tkfont.families() if 'WenQuanYi' in f or '文泉' in f]; \
  print('\n'.join(families)); \
  root.destroy()"
```

### 方法2: 启动程序后直接观察

程序启动后，GUI界面应能正常显示中文文字，不会出现乱码。

## 镜像大小对比

| 版本 | 镜像大小 | 说明 |
|------|---------|------|
| 无中文字体 | ~319MB | 会出现中文乱码 |
| 有中文字体 | ~336MB | 中文正常显示 ✅ |

增加约 17MB 中文字体文件。

## 自定义字体（可选）

如需添加其他中文字体，修改 Dockerfile：

```dockerfile
# 在安装系统依赖部分添加其他字体包
RUN apt-get update && apt-get install -y \
    python3-tk \
    fonts-wqy-zenhei \
    fonts-noto-cjk \
    fonts-arphic-uming \
    # ... 其他依赖
    && rm -rf /var/lib/apt/lists/*
```

然后重新构建：

```bash
docker-compose build --no-cache
docker-compose up -d
```

## 常见问题

### Q: 还是显示乱码？

**A:** 可能原因：

1. 字体未正确安装
   ```bash
   docker exec tchmaterial-parser fc-list :lang=zh
   ```

2. 需要重新构建镜像
   ```bash
   docker-compose down
   docker-compose build --no-cache
   docker-compose up -d
   ```

3. 检查容器日志
   ```bash
   docker-compose logs
   ```

### Q: 可以使用其他中文字体吗？

**A:** 可以。支持的Debian中文字体包：

- `fonts-wqy-zenhei` (文泉驿正黑) - 默认已安装
- `fonts-wqy-microhei` (文泉驿微米黑)
- `fonts-noto-cjk` (Google Noto CJK，约 200MB)
- `fonts-arphic-uming` (文鼎PL简体宋体)

### Q: 字体文件太大怎么办？

**A:** 文泉驿正黑（17MB）是最平衡的选择：
- ✅ 字体完整
- ✅ 显示效果好
- ✅ 文件大小适中

如果必须更小，可以考虑：
- 只保留基本字符集
- 使用更小的字体包（如 `fonts-wqy-microhei`）

---

**现在GUI界面应该能够正常显示中文了！** 🎉
