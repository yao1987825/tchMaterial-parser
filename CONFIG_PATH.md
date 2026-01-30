# 📁 配置文件路径说明

## 🎯 正确的配置文件路径

### 本地环境

**路径**: `~/.config/tchMaterial-parser/data.json`

**实际路径**: `/home/yao/.config/tchMaterial-parser/data.json`

```bash
# 查看配置文件
cat ~/.config/tchMaterial-parser/data.json

# 配置目录
~/.config/tchMaterial-parser/
```

---

### Docker环境

**宿主机路径**: `./data/data.json`

**容器内路径**: `/home/app/.config/tchMaterial-parser/data.json`

```bash
# Docker挂载配置
# docker-compose.yml 中：
volumes:
  - ./data:/home/app/.config/tchMaterial-parser

# 宿主机保存Token到:
./get-token.sh --docker

# 保存路径: ./data/data.json

# 容器内读取路径:
/home/app/.config/tchMaterial-parser/data.json
```

---

## 📋 路径对照表

| 环境 | 宿主机路径 | 容器内路径 |
|------|-----------|-----------|
| 本地 | `~/.config/tchMaterial-parser/data.json` | N/A |
| Docker | `./data/data.json` | `/home/app/.config/tchMaterial-parser/data.json` |

---

## 🔧 脚本中的路径设置

### Python脚本配置

```python
# scripts/get_token.py

PROJECT_ROOT = Path(__file__).parent.parent
DOCKER_CONFIG = PROJECT_ROOT / "data" / "data.json"
LOCAL_CONFIG = Path.home() / ".config" / "tchMaterial-parser" / "data.json"
```

### 路径解析

```python
# LOCAL_CONFIG 解析过程
Path.home()                      # → /home/yao
  / ".config"                      # → /home/yao/.config
  / "tchMaterial-parser"           # → /home/yao/.config/tchMaterial-parser
  / "data.json"                    # → /home/yao/.config/tchMaterial-parser/data.json

# DOCKER_CONFIG 解析过程
Path(__file__).parent.parent        # → /home/yao/开发项目/tchMaterial-parser
  / "data"                         # → /home/yao/开发项目/tchMaterial-parser/data
  / "data.json"                    # → /home/yao/开发项目/tchMaterial-parser/data/data.json
```

---

## ✅ 验证路径

### 本地环境

```bash
# 1. 检查目录是否存在
ls -la ~/.config/tchMaterial-parser/

# 2. 如果不存在，创建目录
mkdir -p ~/.config/tchMaterial-parser

# 3. 获取Token并保存
./get-token.sh

# 4. 验证文件
cat ~/.config/tchMaterial-parser/data.json
```

### Docker环境

```bash
# 1. 检查目录是否存在
ls -la data/

# 2. 如果不存在，创建目录
mkdir -p data

# 3. 获取Token并保存
./get-token.sh --docker

# 4. 验证文件
cat data/data.json

# 5. 验证容器内路径
docker exec tchmaterial-parser cat /home/app/.config/tchMaterial-parser/data.json
```

---

## 📝 配置文件格式

```json
{
  "AccessToken": "your_access_token_here"
}
```

---

## ⚠️ 注意事项

### 1. 拼写正确性

- ✅ **正确**: `.config` （config）
- ❌ **错误**: `.comfig` （拼写错误）

### 2. 权限设置

```bash
# 本地环境
chmod 755 ~/.config/tchMaterial-parser
chmod 644 ~/.config/tchMaterial-parser/data.json

# Docker环境
chmod 755 data/
chmod 644 data/data.json
```

### 3. Git忽略

配置文件已添加到 `.gitignore`：

```gitignore
# Token配置（可选，根据需求决定是否忽略）
# data/data.json
```

**建议**: 如果不想提交Token到Git，确保data.json被忽略。

---

## 🔄 原程序的配置文件读取

原程序 `src/tchMaterial-parser.pyw` 中的配置文件读取逻辑：

```python
# Linux系统
token_config_path = os.path.join(
    os.path.expanduser("~"),
    ".config",
    "tchMaterial-parser",
    "data.json"
)
```

这对应路径：`~/.config/tchMaterial-parser/data.json`

---

## 🎯 总结

| 环境 | 保存路径 | 说明 |
|------|---------|------|
| 本地 | `~/.config/tchMaterial-parser/data.json` | 用户主目录下的配置 |
| Docker | `./data/data.json` | 项目根目录下的数据目录 |

**重要**:
- ✅ 路径是正确的（`.config`，不是 `.comfig`）
- ✅ 使用 `get-token.sh --docker` 时保存到 `./data/data.json`
- ✅ 不加 `--docker` 时保存到 `~/.config/tchMaterial-parser/data.json`

---

**配置文件路径说明完毕！** ✅
