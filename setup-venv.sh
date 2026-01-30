#!/bin/bash
# 虚拟环境设置脚本

echo "======================================"
echo "  设置Python虚拟环境"
echo "======================================"
echo

# 检查Python版本
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3未安装"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ 检测到Python版本: $PYTHON_VERSION"

# 创建虚拟环境
if [ -d "venv" ]; then
    echo "⚠️  虚拟环境已存在"
    read -p "是否重新创建？(y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🗑️  删除现有虚拟环境..."
        rm -rf venv
        python3 -m venv venv
        echo "✅ 虚拟环境已重建"
    else
        echo "✅ 使用现有虚拟环境"
    fi
else
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    echo "✅ 虚拟环境创建成功"
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 升级pip
echo "⬆️  升级pip..."
pip install --upgrade pip --quiet

# 安装Selenium依赖
if [ -f "scripts/requirements-selenium.txt" ]; then
    echo "📥 安装Selenium依赖..."
    pip install -r scripts/requirements-selenium.txt
fi

# 安装项目依赖（可选）
if [ -f "requirements.txt" ]; then
    echo "📥 安装项目依赖..."
    pip install -r requirements.txt
fi

echo
echo "======================================"
echo "✅ 虚拟环境设置完成！"
echo "======================================"
echo
echo "使用方法："
echo "  1. 激活虚拟环境: source venv/bin/activate"
echo "  2. 运行脚本: python scripts/get_token.py"
echo "  3. 或使用一键脚本: ./get-token.sh"
echo
echo "退出虚拟环境: deactivate"
