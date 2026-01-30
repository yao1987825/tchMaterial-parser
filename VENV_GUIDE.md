# 🐍 Python虚拟环境使用指南

## 📋 目录
- [什么是虚拟环境](#什么是虚拟环境)
- [为什么要使用虚拟环境](#为什么要使用虚拟环境)
- [快速设置](#快速设置)
- [常用操作](#常用操作)
- [最佳实践](#最佳实践)

---

## 什么是虚拟环境

Python虚拟环境是一个独立的Python运行环境，包含：
- 独立的Python解释器
- 独立的包安装目录
- 隔离的依赖管理

---

## 为什么要使用虚拟环境

### ✅ 优势

1. **依赖隔离**: 避免与系统Python包冲突
2. **版本管理**: 不同项目使用不同版本的包
3. **环境一致性**: 团队成员使用相同的依赖版本
4. **易于清理**: 可以直接删除venv目录

### ❌ 不使用虚拟环境的问题

- 全局安装的包可能被其他程序覆盖
- 不同项目依赖冲突
- 难以追踪项目依赖
- 难以清理和重置环境

---

## 快速设置

### 自动设置（推荐）

```bash
./setup-venv.sh
```

### 手动设置

```bash
# 1. 创建虚拟环境
python3 -m venv venv

# 2. 激活虚拟环境
source venv/bin/activate

# 3. 升级pip
pip install --upgrade pip

# 4. 安装项目依赖
pip install -r requirements.txt

# 5. 安装Selenium依赖
pip install -r scripts/requirements-selenium.txt
```

---

## 常用操作

### 激活虚拟环境

```bash
# Linux/Mac
source venv/bin/activate

# Windows (cmd)
venv\Scripts\activate.bat

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

**激活后的提示**: 提示符会显示 `(venv)`

```bash
(venv) user@host:~/tchMaterial-parser$ 
```

### 停用虚拟环境

```bash
deactivate
```

### 查看已安装的包

```bash
# 列出所有包
pip list

# 格式化输出
pip list --format=columns

# 查看特定包
pip show selenium
```

### 安装新包

```bash
# 安装单个包
pip install package-name

# 安装特定版本
pip install package-name==1.0.0

# 从requirements文件安装
pip install -r requirements.txt

# 升级包
pip install --upgrade package-name
```

### 卸载包

```bash
# 卸载单个包
pip uninstall package-name

# 卸载多个包
pip uninstall package1 package2

# 清理不再使用的包
pip cache purge
```

### 导出依赖

```bash
# 生成requirements.txt
pip freeze > requirements.txt

# 仅生成项目依赖（不含系统包）
pip list --format=freeze > requirements.txt
```

---

## 最佳实践

### 1. 不要提交虚拟环境到Git

虚拟环境应该被忽略：

```gitignore
# .gitignore
venv/
env/
ENV/
```

### 2. 使用requirements.txt管理依赖

```bash
# 安装时
pip install -r requirements.txt

# 添加新包后更新
pip freeze > requirements.txt
```

### 3. 使用绝对路径或激活后运行

```bash
# 错误方式
python scripts/get_token.py

# 正确方式
source venv/bin/activate
python scripts/get_token.py

# 或使用绝对路径
./venv/bin/python scripts/get_token.py
```

### 4. 定期更新依赖

```bash
# 查看过期的包
pip list --outdated

# 更新所有包
pip list --outdated --format=freeze | grep -v '^\-e' | cut -d = -f 1 | xargs -n1 pip install -U

# 更新pip
pip install --upgrade pip
```

### 5. 重置虚拟环境

如果环境出现问题，可以重建：

```bash
# 删除虚拟环境
rm -rf venv

# 重新创建
./setup-venv.sh
```

---

## 项目中的虚拟环境使用

### Token获取脚本

```bash
# 激活虚拟环境
source venv/bin/activate

# 运行脚本
python scripts/get_token.py --docker
```

### 一键脚本

使用 `get-token.sh` 会自动激活虚拟环境：

```bash
./get-token.sh --docker
```

---

## 故障排查

### 问题: 虚拟环境无法激活

**症状**: `source: venv/bin/activate: No such file`

**解决**:
```bash
# 重新创建虚拟环境
rm -rf venv
python3 -m venv venv
source venv/bin/activate
```

### 问题: 找不到已安装的包

**症状**: `ModuleNotFoundError`

**检查**:
```bash
# 确认虚拟环境已激活
echo $VIRTUAL_ENV

# 检查Python路径
which python

# 查看已安装的包
pip list
```

**解决**: 确保已激活虚拟环境

### 问题: pip命令未找到

**症状**: `pip: command not found`

**解决**:
```bash
# 使用python -m pip
python -m pip install package-name

# 或重新安装pip
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python get-pip.py
```

---

## 资源链接

- [Python官方虚拟环境文档](https://docs.python.org/3/tutorial/venv.html)
- [pip官方文档](https://pip.pypa.io/)
- [项目文档](GET_TOKEN.md)

---

**掌握虚拟环境，让Python开发更高效！** 🚀
