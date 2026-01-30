# 🐳 Docker 快速使用指南

## 🚀 快速开始（推荐）

### 一键启动
```bash
./start.sh
```

### 停止并清理
```bash
./stop.sh
```

---

## 📋 详细步骤

### 1. 首次使用

```bash
# 授予X11权限（允许容器显示GUI）
xhost +local:docker

# 启动容器
docker-compose up -d

# 查看运行状态
docker-compose ps
```

### 2. 日常使用

```bash
# 启动
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止
docker-compose down
```

### 3. 停止使用

```bash
# 停止容器
docker-compose down

# 清理X11权限
xhost -local:docker
```

---

## 📁 目录说明

```
tchMaterial-parser/
├── Dockerfile              # Docker镜像构建文件
├── docker-compose.yml      # Docker编排配置
├── start.sh               # 一键启动脚本 ⭐
├── stop.sh                # 一键停止脚本 ⭐
├── DOCKER_USAGE.md         # 完整使用文档
├── downloads/             # 下载的PDF文件保存位置 ✨
└── data/                  # Access Token配置保存位置 ✨
```

---

## ✨ 功能特性

- ✅ 完全隔离，不影响宿主机系统
- ✅ GUI界面正常显示（含中文字体支持）
- ✅ PDF文件自动保存到 `downloads/` 目录
- ✅ Token持久化保存到 `data/` 目录
- ✅ 跨平台支持（Linux/Windows/Mac）

---

## ⚠️ 常见问题

### GUI窗口未显示？

```bash
# 检查DISPLAY变量
echo $DISPLAY

# 重新授予X11权限
xhost +local:docker

# 重启容器
docker-compose restart
```

### 无法下载文件？

```bash
# 查看容器日志
docker-compose logs

# 检查网络连接
docker exec -it tchmaterial-parser ping -c 3 8.8.8.8
```

### 完全重置？

```bash
# 停止并删除容器
docker-compose down

# 删除镜像
docker rmi tchmaterial-parser-tchmaterial-parser

# 重新构建
docker-compose build --no-cache
docker-compose up -d
```

---

## 📖 更多帮助

详细说明请查看 [DOCKER_USAGE.md](DOCKER_USAGE.md)

---

## 🎯 系统要求

- Linux系统（Ubuntu 20.04+ / Debian 10+ / Arch等）
- Docker 20.10+
- Docker Compose 2.0+
- X Server（默认已安装）

---

**享受在Docker容器中无缝使用国家中小学智慧教育平台资源下载工具！** 📚
