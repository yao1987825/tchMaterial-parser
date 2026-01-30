# ✅ 配置文件路径已确认正确

## 📋 说明

配置文件路径设置已经正确，无需修改。

---

## 🎯 正确的配置文件路径

### 本地环境

```
~/.config/tchMaterial-parser/data.json
```

**实际路径**: `/home/yao/.config/tchMaterial-parser/data.json`

### Docker环境

```
./data/data.json  （宿主机）
/home/app/.config/tchMaterial-parser/data.json  （容器内）
```

---

## ✅ 已确认的内容

### 1. 脚本配置路径

```python
# scripts/get_token.py

# Docker环境配置
DOCKER_CONFIG = PROJECT_ROOT / "data" / "data.json"

# 本地环境配置
LOCAL_CONFIG = Path.home() / ".config" / "tchMaterial-parser" / "data.json"
```

**路径解析**:
- `LOCAL_CONFIG` → `/home/yao/.config/tchMaterial-parser/data.json` ✅
- `DOCKER_CONFIG` → `./data/data.json` ✅

### 2. Docker挂载配置

```yaml
# docker-compose.yml

volumes:
  - ./data:/home/app/.config/tchMaterial-parser
```

**挂载对应**:
- 宿主机: `./data/` → 容器内: `/home/app/.config/tchMaterial-parser/`

### 3. 原程序读取逻辑

原程序 `src/tchMaterial-parser.pyw` 读取路径：

```python
# Linux系统
~/.config/tchMaterial-parser/data.json
```

**完全一致** ✅

---

## 📝 使用示例

### 本地环境使用

```bash
# 不加 --docker 参数，保存到本地配置
./get-token.sh

# 保存路径: ~/.config/tchMaterial-parser/data.json
```

### Docker环境使用

```bash
# 加上 --docker 参数，保存到Docker配置
./get-token.sh --docker

# 保存路径: ./data/data.json
# 容器内: /home/app/.config/tchMaterial-parser/data.json
```

---

## 📁 文件结构

```
tchMaterial-parser/
├── data/                       # Docker数据目录
│   └── data.json             # Docker配置文件
├── scripts/
│   └── get_token.py          # Token获取脚本
└── ... (其他文件)
```

本地用户主目录:

```
~/.config/
└── tchMaterial-parser/
    └── data.json            # 本地配置文件
```

---

## 🔍 验证路径

### 验证本地配置

```bash
# 检查本地配置文件
cat ~/.config/tchMaterial-parser/data.json
```

### 验证Docker配置

```bash
# 检查Docker配置文件
cat data/data.json

# 检查容器内配置
docker exec tchmaterial-parser cat /home/app/.config/tchMaterial-parser/data.json
```

---

## 📖 详细文档

完整的配置文件路径说明请查看: [CONFIG_PATH.md](CONFIG_PATH.md)

---

## ✅ 结论

配置文件路径设置已经完全正确：

- ✅ 本地环境: `~/.config/tchMaterial-parser/data.json`
- ✅ Docker环境: `./data/data.json`
- ✅ 与原程序读取逻辑一致
- ✅ Docker挂载配置正确

**无需修改任何配置！** 🎉

---

**配置文件路径已确认正确，可以正常使用！** ✅
