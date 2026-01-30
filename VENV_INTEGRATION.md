# 🎉 虚拟环境集成完成！

## ✅ 已创建的文件

### 脚本文件
| 文件 | 类型 | 大小 | 说明 |
|------|------|------|------|
| `setup-venv.sh` | Shell脚本 | ~2KB | 虚拟环境设置脚本 ⭐ |
| `get-token.sh` | Shell脚本 | ~1KB | 一键获取Token脚本 ⭐ |

### Python脚本
| 文件 | 大小 | 说明 |
|------|------|------|
| `scripts/get_token.py` | ~8KB | Token获取主脚本 |
| `scripts/requirements-selenium.txt` | ~50B | Selenium依赖配置 |

### 文档文件
| 文件 | 大小 | 说明 |
|------|------|------|
| `GET_TOKEN.md` | ~8KB | Token获取完整文档 |
| `VENV_GUIDE.md` | ~6KB | 虚拟环境使用指南 |

### 配置文件
| 文件 | 修改 | 说明 |
|------|------|------|
| `.gitignore` | 更新 | 添加venv忽略规则 |

---

## 🚀 快速开始

### 首次使用（推荐）

```bash
# 1. 设置虚拟环境（仅一次）
./setup-venv.sh

# 2. 获取Token（Docker环境）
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

## 📦 虚拟环境信息

- **环境目录**: `venv/`（自动创建，~50-100MB）
- **Python版本**: 3.10.12
- **依赖隔离**: ✅ 完全隔离
- **Git忽略**: ✅ 已配置

---

## ✨ 核心功能

### 1. 虚拟环境设置脚本

```bash
./setup-venv.sh
```

**功能**:
- ✅ 自动创建Python虚拟环境
- ✅ 检测并升级pip
- ✅ 自动安装Selenium依赖
- ✅ 支持重建现有环境
- ✅ 友好的交互提示

### 2. Token获取脚本

```bash
# Docker环境
./get-token.sh --docker

# 本地环境
./get-token.sh

# 使用Firefox浏览器
./get-token.sh --browser firefox
```

**功能**:
- ✅ 自动打开浏览器
- ✅ 等待用户登录
- ✅ 自动提取Token
- ✅ 保存到配置文件
- ✅ 支持多种浏览器
- ✅ Docker环境集成

### 3. Python脚本

```bash
# 激活虚拟环境
source venv/bin/activate

# 运行脚本
python scripts/get_token.py --docker
```

**参数**:
- `--browser`: 选择浏览器（chrome/firefox）
- `--docker`: 保存到Docker配置
- `--no-save`: 仅显示Token
- `--output`: 自定义输出路径
- `--timeout`: 登录超时时间
- `--headless`: 无头模式

---

## 📁 完整项目结构

```
tchMaterial-parser/
├── scripts/                      # 脚本目录
│   ├── get_token.py            # Token获取主脚本 ✨
│   └── requirements-selenium.txt # Selenium依赖 ✨
├── venv/                       # 虚拟环境（自动生成）
├── setup-venv.sh              # 虚拟环境设置 ✨
├── get-token.sh               # 一键获取Token ✨
├── GET_TOKEN.md               # Token获取文档 ✨
├── VENV_GUIDE.md             # 虚拟环境指南 ✨
├── Dockerfile                 # Docker镜像配置
├── docker-compose.yml         # Docker编排配置
├── start.sh                  # Docker启动脚本
├── stop.sh                   # Docker停止脚本
├── data/                     # Docker数据目录
├── downloads/                # 下载文件目录
└── ... (其他项目文件)
```

---

## 🎯 使用场景

### 场景1: 首次设置Docker环境

```bash
# 1. 设置虚拟环境
./setup-venv.sh

# 2. 获取Token
./get-token.sh --docker

# 3. 启动容器
./start.sh

# 4. 重启加载Token
docker-compose restart
```

### 场景2: 定期更新Token

```bash
# 快速更新
./get-token.sh --docker
docker-compose restart
```

### 场景3: 本地开发使用

```bash
# 1. 激活虚拟环境
source venv/bin/activate

# 2. 获取Token
python scripts/get_token.py

# 3. 运行下载工具
python src/tchMaterial-parser.pyw
```

---

## 🔧 常用命令

### 虚拟环境操作

```bash
# 激活虚拟环境
source venv/bin/activate

# 停用虚拟环境
deactivate

# 重建虚拟环境
rm -rf venv && ./setup-venv.sh

# 查看已安装的包
source venv/bin/activate && pip list
```

### Token获取操作

```bash
# Docker环境
./get-token.sh --docker

# 本地环境
./get-token.sh

# 指定浏览器
./get-token.sh --browser firefox

# 仅显示Token
./get-token.sh --no-save

# 增加超时时间
./get-token.sh --docker --timeout 600
```

### Docker集成操作

```bash
# 获取Token并重启
./get-token.sh --docker && docker-compose restart

# 查看容器日志
docker-compose logs

# 查看配置文件
cat data/data.json
```

---

## 📚 文档索引

| 文档 | 用途 |
|------|------|
| [QUICKSTART.md](QUICKSTART.md) | Docker快速开始 |
| [DOCKER_README.md](DOCKER_README.md) | Docker完整说明 |
| [DOCKER_USAGE.md](DOCKER_USAGE.md) | Docker详细使用 |
| [FONT_SUPPORT.md](FONT_SUPPORT.md) | 中文字体支持 |
| [GET_TOKEN.md](GET_TOKEN.md) | Token获取指南 ⭐ |
| [VENV_GUIDE.md](VENV_GUIDE.md) | 虚拟环境指南 ⭐ |

---

## ⚠️ 注意事项

### 1. 虚拟环境

- ✅ 虚拟环境目录已添加到.gitignore
- ✅ 不需要提交到Git仓库
- ✅ 每个开发者需要独立创建

### 2. 浏览器要求

- **Chrome**: 需要80+版本
- **Firefox**: 需要70+版本
- 确保浏览器已正确安装

### 3. 网络要求

- 需要能访问 `smartedu.cn`
- 需要能下载浏览器驱动
- 建议使用稳定的网络连接

### 4. Token管理

- Token有效期约7天
- 建议定期更新
- Token保存在本地，不会上传

---

## 🐛 故障排查

### 问题: 虚拟环境未激活

**解决**:
```bash
# 使用一键脚本
./get-token.sh

# 或手动激活
source venv/bin/activate
```

### 问题: 缺少Selenium依赖

**解决**:
```bash
# 重新设置虚拟环境
./setup-venv.sh
```

### 问题: 浏览器驱动下载失败

**解决**:
```bash
# 检查网络连接
ping -c 3 google.com

# 手动安装驱动
# 详见 GET_TOKEN.md 文档
```

### 问题: Token保存失败

**检查**:
```bash
# 检查目录权限
ls -la data/

# 创建目录
mkdir -p data
```

---

## 🎉 完成状态

### ✅ 已完成

- [x] 创建虚拟环境设置脚本
- [x] 创建Token获取Python脚本
- [x] 创建Selenium依赖配置
- [x] 创建一键获取脚本
- [x] 创建使用文档
- [x] 创建虚拟环境指南
- [x] 更新.gitignore
- [x] 赋予脚本执行权限

### 📝 待执行（由用户）

- [ ] 运行 `./setup-venv.sh` 创建虚拟环境
- [ ] 运行 `./get-token.sh --docker` 获取Token
- [ ] 重启Docker容器加载Token

---

## 🚀 立即开始

### 三步启动

```bash
# 第1步：设置虚拟环境
./setup-venv.sh

# 第2步：获取Token
./get-token.sh --docker

# 第3步：重启容器
docker-compose restart
```

---

**虚拟环境集成完成！享受自动获取Token的便利！** 🎉
