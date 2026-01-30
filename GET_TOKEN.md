# 🔑 Access Token 获取指南

## 📋 目录
- [快速开始](#快速开始)
- [虚拟环境设置](#虚拟环境设置)
- [使用方法](#使用方法)
- [参数说明](#参数说明)
- [Docker集成](#docker集成)
- [故障排查](#故障排查)

---

## 快速开始

### 首次使用（推荐）

```bash
# 1. 设置虚拟环境
./setup-venv.sh

# 2. 一键获取Token（Docker环境）
./get-token.sh --docker

# 3. 重启容器
docker-compose restart
```

### 本地环境使用

```bash
# 1. 设置虚拟环境
./setup-venv.sh

# 2. 获取Token
./get-token.sh
```

---

## 虚拟环境设置

### 自动设置（推荐）

```bash
./setup-venv.sh
```

脚本会自动：
- ✅ 创建Python虚拟环境
- ✅ 升级pip
- ✅ 安装Selenium依赖
- ✅ 安装项目依赖（可选）

### 手动设置

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 升级pip
pip install --upgrade pip

# 安装依赖
pip install -r scripts/requirements-selenium.txt
```

### 激活/停用虚拟环境

```bash
# 激活
source venv/bin/activate

# 停用
deactivate
```

---

## 使用方法

### 方法1: 使用一键脚本（推荐）

```bash
# Docker环境
./get-token.sh --docker

# 本地环境
./get-token.sh

# 使用Firefox浏览器
./get-token.sh --browser firefox
```

### 方法2: 手动运行Python脚本

```bash
# 激活虚拟环境
source venv/bin/activate

# Docker环境
python scripts/get_token.py --docker

# 本地环境
python scripts/get_token.py

# 仅显示Token
python scripts/get_token.py --no-save

# 指定保存路径
python scripts/get_token.py --output /path/to/token.txt
```

---

## 参数说明

### 基本参数

| 参数 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--browser` | `-b` | 浏览器类型 | chrome |
| `--docker` | `-d` | 保存到Docker配置目录 | - |
| `--output` | `-o` | 自定义输出文件 | - |
| `--no-save` | `-n` | 仅显示Token，不保存 | - |
| `--timeout` | `-t` | 登录超时时间（秒） | 300 |
| `--headless` | - | 无头模式运行 | - |

### 浏览器选择

```bash
# Chrome浏览器（推荐）
python scripts/get_token.py --browser chrome

# Firefox浏览器
python scripts/get_token.py --browser firefox
```

### 保存选项

```bash
# Docker环境（保存到 ./data/data.json，会被挂载到容器内）
python scripts/get_token.py --docker

# 本地环境（保存到 ~/.config/tchMaterial-parser/data.json）
python scripts/get_token.py

# 自定义路径
python scripts/get_token.py --output /path/to/token.json

# 仅显示，不保存
python scripts/get_token.py --no-save
```

**配置文件路径说明**:
- **Docker环境**: `./data/data.json` （宿主机）→ `/home/app/.config/tchMaterial-parser/data.json` （容器内）
- **本地环境**: `~/.config/tchMaterial-parser/data.json` （即 `/home/yao/.config/tchMaterial-parser/data.json`）

---

## Docker集成

### Docker环境完整流程

```bash
# 1. 设置虚拟环境（仅首次）
./setup-venv.sh

# 2. 获取Token（会保存到 data/data.json）
./get-token.sh --docker

# 3. 重启容器加载新Token
docker-compose restart

# 4. 验证
docker-compose logs
```

### 自动化脚本

创建 `get-token-docker.sh`:

```bash
#!/bin/bash
# 获取Token并重启Docker容器

./get-token.sh --docker
docker-compose restart
```

---

## 故障排查

### 问题1: 虚拟环境未激活

**症状**: 警告"未检测到虚拟环境"

**解决**:
```bash
# 使用一键脚本
./get-token.sh

# 或手动激活
source venv/bin/activate
python scripts/get_token.py
```

### 问题2: 浏览器驱动下载失败

**症状**: "ChromeDriverManager().install()" 失败

**解决**:
```bash
# 检查网络连接
ping -c 3 google.com

# 手动安装驱动（Chrome）
wget https://chromedriver.storage.googleapis.com/LATEST_RELEASE
# 根据版本下载对应驱动
```

### 问题3: 登录超时

**症状**: "等待登录超时"

**解决**:
```bash
# 增加超时时间
python scripts/get_token.py --timeout 600
```

### 问题4: Token保存失败

**症状**: "保存Token失败"

**检查**:
```bash
# 检查目录权限
ls -la data/

# 创建目录（Docker）
mkdir -p data

# 创建目录（本地）
mkdir -p ~/.config/tchMaterial-parser
```

**配置文件路径**:
- Docker环境: `./data/data.json`
- 本地环境: `~/.config/tchMaterial-parser/data.json`

### 问题5: 浏览器未安装

**症状**: 找不到Chrome/Firefox

**解决**:
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install chromium-browser firefox

# 检查安装
google-chrome --version
firefox --version
```

---

## 高级用法

### 无头模式（不显示浏览器）

```bash
python scripts/get_token.py --headless
```

注意：无头模式需要已经登录的cookie，否则需要手动登录。

### 批量获取多个Token

创建 `get-tokens.sh`:

```bash
#!/bin/bash
# 批量获取Token

for i in {1..3}; do
    echo "获取第 $i 个Token..."
    ./get-token.sh --docker
    mv data/data.json "data/token_$i.json"
    echo
done
```

### 定时更新Token

使用cron定时任务：

```bash
# 编辑crontab
crontab -e

# 每周日凌晨3点更新Token
0 3 * * 0 cd /path/to/tchMaterial-parser && ./get-token.sh --docker && docker-compose restart
```

---

## 安全建议

1. **不要分享Token**: Token包含您的账号信息
2. **定期更新**: Token有效期约7天，建议定期更新
3. **本地存储**: Token仅保存在本地，不会上传
4. **权限控制**: 确保 `data/` 目录权限正确

---

## 常见问题

### Q: Token有效期多久？

**A**: 通常7天，过期后需要重新获取。

### Q: 可以跳过获取Token吗？

**A**: 可以，但下载方法不稳定，建议设置Token。

### Q: 需要每次重启都重新获取吗？

**A**: 不需要，Token会保存在配置文件中，容器重启后自动加载。

### Q: 支持哪些浏览器？

**A**: 
- ✅ Google Chrome (推荐)
- ✅ Mozilla Firefox
- ✅ Microsoft Edge (需修改脚本)

---

## 技术支持

如有问题：
1. 查看本文档的[故障排查](#故障排查)章节
2. 检查脚本输出的错误信息
3. 确保网络连接正常

---

**享受自动获取Token的便利！** 🚀
