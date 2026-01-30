# 🎉 Docker容器化完成！

## ✅ 构建成功

所有Docker配置文件已创建，镜像构建成功！

## 📦 已创建的文件

| 文件 | 说明 |
|------|------|
| `Dockerfile` | Docker镜像构建配置（含中文字体） |
| `docker-compose.yml` | 容器编排配置 |
| `.dockerignore` | 构建忽略文件 |
| `start.sh` | ⭐ 一键启动脚本 |
| `stop.sh` | ⭐ 一键停止脚本 |
| `DOCKER_USAGE.md` | 完整使用文档 |
| `QUICKSTART.md` | 🚀 快速开始指南 |
| `FONT_SUPPORT.md` | 📝 中文字体支持说明 |

## 🐳 镜像信息

- **镜像名称**: `tchmaterial-parser-tchmaterial-parser:latest`
- **镜像大小**: ~336MB（包含中文字体）
- **状态**: ✅ 构建成功

## 🚀 快速开始

### 方式1: 使用启动脚本（推荐）

```bash
./start.sh
```

### 方式2: 手动启动

```bash
# 授予X11权限
xhost +local:docker

# 启动容器
docker-compose up -d

# 查看日志
docker-compose logs -f
```

## ✨ 功能特性

- ✅ **完全隔离** - 不影响宿主机系统
- ✅ **GUI显示** - 界面正常显示
- ✅ **中文字体** - 内置文泉驿正黑字体，中文正常显示
- ✅ **PDF保存** - 自动保存到 `downloads/` 目录
- ✅ **Token持久化** - 配置保存在 `data/` 目录
- ✅ **跨平台** - 支持Linux/Windows/Mac

## 📁 目录结构

启动后自动创建：

```
tchMaterial-parser/
├── Dockerfile              # Docker镜像构建文件
├── docker-compose.yml      # Docker编排配置
├── start.sh              # 一键启动脚本
├── stop.sh               # 一键停止脚本
├── downloads/            # 下载的PDF文件保存位置 ✨
└── data/                 # Access Token配置保存位置 ✨
```

## 🔧 常用命令

```bash
# 启动
./start.sh
# 或
docker-compose up -d

# 停止
./stop.sh
# 或
docker-compose down

# 查看日志
docker-compose logs -f

# 重启
docker-compose restart

# 进入容器调试
docker exec -it tchmaterial-parser bash
```

## 🎯 使用说明

1. **启动程序**: 运行 `./start.sh`
2. **GUI界面**: 会在您的屏幕上显示，中文正常显示
3. **下载PDF**: 文件自动保存到 `downloads/` 目录
4. **设置Token**: 配置自动保存在 `data/` 目录
5. **停止使用**: 运行 `./stop.sh`

## 📖 详细文档

- **快速开始**: 查看 [QUICKSTART.md](QUICKSTART.md)
- **完整使用文档**: 查看 [DOCKER_USAGE.md](DOCKER_USAGE.md)
- **中文字体说明**: 查看 [FONT_SUPPORT.md](FONT_SUPPORT.md)

## ⚠️ 注意事项

- 需要X Server（Linux桌面环境默认支持）
- 首次启动需要X11权限：`xhost +local:docker`
- 停止后清理权限：`xhost -local:docker`
- 容器使用 `network_mode: host`，可直接访问网络

## 🐛 故障排查

### GUI未显示？

```bash
# 检查DISPLAY变量
echo $DISPLAY

# 重新授权
xhost +local:docker

# 重启容器
docker-compose restart
```

### 中文乱码？

```bash
# 检查字体
docker exec tchmaterial-parser fc-list :lang=zh

# 重新构建
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### 无法下载？

```bash
# 查看日志
docker-compose logs

# 检查网络
docker exec tchmaterial-parser ping -c 3 8.8.8.8
```

## 🎉 完成！

**现在您可以享受在Docker容器中无缝使用国家中小学智慧教育平台资源下载工具了！**

**立即开始**: `./start.sh` 🚀
