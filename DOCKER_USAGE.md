# Docker 使用指南

## 📋 目录
- [系统要求](#系统要求)
- [快速开始](#快速开始)
- [详细说明](#详细说明)
- [常见问题](#常见问题)
- [安全建议](#安全建议)

---

## 系统要求

### 验证安装
```bash
docker --version
docker-compose --version
echo $DISPLAY  # 应该输出类似 :0 或 :1
```

### 必需
- **操作系统**: Linux (Ubuntu 20.04+, Debian 10+, Arch Linux等)
- **Docker**: 20.10+
- **Docker Compose**: 2.0+
- **X Server**: 默认已安装（Linux桌面环境）
```bash
docker --version
docker-compose --version
echo $DISPLAY  # 应该输出类似 :0 或 :1
```

---

## 快速开始

### 1. 首次启动（构建+运行）

```bash
# 步骤1: 授予X11权限
xhost +local:docker

# 步骤2: 构建并启动容器
docker-compose up -d

# 步骤3: 查看运行状态
docker-compose ps

# 步骤4: 查看日志（可选）
docker-compose logs -f
```

**完成！** GUI界面应该会在您的屏幕上显示。

### 2. 停止容器

```bash
docker-compose down
```

### 3. 清理X11权限（停止后）

```bash
xhost -local:docker
```

---

## 详细说明

### 目录结构

运行后会在项目根目录自动创建：

```
tchMaterial-parser/
├── Dockerfile
├── docker-compose.yml
├── downloads/           # 下载的PDF文件保存位置
└── data/               # Access Token等配置保存位置
```

### 挂载说明

| 宿主机路径 | 容器路径 | 用途 |
|-----------|---------|------|
| `./downloads` | `/home/app/downloads` | PDF文件下载目录 |
| `./data` | `/home/app/.config/tchMaterial-parser` | Token配置持久化 |

### 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `DISPLAY` | `${DISPLAY}` | X11显示服务器地址 |
| `QT_X11_NO_MITSHM` | `1` | 禁用MIT-SHM，避免共享内存问题 |

---

## 常见问题

### Q1: 启动后没有看到GUI窗口

**可能原因及解决方案：**

1. **X11权限未授予**
   ```bash
   xhost +local:docker
   docker-compose restart
   ```

2. **DISPLAY环境变量错误**
   ```bash
   echo $DISPLAY
   # 如果为空，请检查桌面环境是否正常运行
   ```

3. **检查容器日志**
   ```bash
   docker-compose logs
   ```

### Q2: 无法下载PDF文件

**检查网络连接：**
```bash
docker exec tchmaterial-parser ping -c 3 r1-ndr-private.ykt.cbern.com.cn
```

**检查下载目录权限：**
```bash
ls -la downloads/
```

### Q3: Token保存失败

**检查data目录权限：**
```bash
ls -la data/
```

**如果不存在，手动创建：**
```bash
mkdir -p data
chmod 777 data
```

### Q4: 容器启动失败

**查看详细错误：**
```bash
docker-compose logs
```

**重新构建镜像：**
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Q5: 如何进入容器调试？

```bash
docker exec -it tchmaterial-parser bash
```

### Q6: 如何更新程序？

```bash
# 拉取最新代码
git pull

# 重新构建并运行
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Q7: 如何完全清理？

```bash
# 停止并删除容器
docker-compose down

# 删除镜像
docker rmi tchmaterial-parser_tchmaterial-parser

# 清理下载的文件（如果需要）
rm -rf downloads/ data/
```

---

## 安全建议

### 开发环境
`xhost +local:docker` 适用于开发环境，允许本地docker用户访问X11。

### 生产环境
如果需要更严格的安全控制：

1. **限制特定容器访问：**
   ```bash
   xhost +local:$(docker inspect -f '{{.Id}}' tchmaterial-parser)
   ```

2. **使用Xauthority（高级）：**
   ```bash
   # 需要额外配置X11认证机制
   ```

### 网络安全
当前使用 `network_mode: host`，容器可以直接访问宿主机网络。如需隔离：

```yaml
# 修改docker-compose.yml
network_mode: bridge
```

---

## 进阶使用

### 自定义下载目录

修改 `docker-compose.yml` 中的volume映射：

```yaml
volumes:
  - /path/to/your/downloads:/home/app/downloads
```

### 后台运行模式

容器默认使用 `restart: unless-stopped`，会自动重启。

### 查看资源占用

```bash
docker stats tchmaterial-parser
```

### 导出配置

```bash
# 备份Token配置
cp -r data/ data_backup/
```

---

## 常用命令速查

```bash
# 启动
docker-compose up -d

# 停止
docker-compose down

# 查看日志
docker-compose logs -f

# 重启
docker-compose restart

# 重新构建
docker-compose build

# 完全重新构建（无缓存）
docker-compose build --no-cache

# 进入容器
docker exec -it tchmaterial-parser bash

# 查看运行状态
docker-compose ps

# 查看资源使用
docker stats tchmaterial-parser
```

---

## 故障排查流程

1. **检查Docker服务**
   ```bash
   systemctl status docker
   ```

2. **检查X11服务**
   ```bash
   ps aux | grep X
   ```

3. **检查容器状态**
   ```bash
   docker-compose ps
   docker-compose logs
   ```

4. **测试X11转发**
   ```bash
   docker run --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix \
     alpine xeyes
   ```

5. **检查网络**
   ```bash
   docker exec tchmaterial-parser ping -c 3 8.8.8.8
   ```

---

## 性能优化

### 减小镜像大小

如果需要更小的镜像，可以考虑：

```dockerfile
# 使用alpine基础镜像（可能需要额外调试）
FROM python:3.10-alpine
```

### 使用多阶段构建（高级）

优化构建过程，减小最终镜像大小。

---

## 技术支持

如遇到问题，请按以下顺序排查：

1. 查看本文档的[常见问题](#常见问题)章节
2. 检查容器日志：`docker-compose logs`
3. 访问项目GitHub提交Issue
4. 提供详细的错误信息、系统环境、Docker版本等

---

## 版本信息

- 程序版本: v3.3.2
- Docker配置版本: 1.0
- 更新日期: 2026-01-30

---

**享受在Docker容器中无缝使用国家中小学智慧教育平台资源下载工具！** 📚
