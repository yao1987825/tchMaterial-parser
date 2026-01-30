#!/bin/bash
# 一键获取Access Token（使用虚拟环境）

set -e  # 遇到错误立即退出

echo "======================================"
echo "  一键获取Access Token"
echo "  (使用虚拟环境)"
echo "======================================"
echo

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "❌ 虚拟环境不存在"
    echo "   请先运行: ./setup-venv.sh"
    exit 1
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 检查依赖
echo "🔍 检查依赖..."
python -c "import selenium" 2>/dev/null || {
    echo "❌ 缺少selenium依赖"
    echo "   正在安装..."
    pip install -r scripts/requirements-selenium.txt
}

# 运行脚本
echo "🚀 启动Token获取脚本..."
echo
python scripts/get_token.py "$@"

# 检查是否为Docker环境
if [ "$1" == "--docker" ] || [ "$1" == "-d" ]; then
    echo
    echo "📝 Token已保存到Docker配置目录"
    echo "   重启容器以加载新Token:"
    echo "   docker-compose restart"
fi

echo
echo "👋 完成！"
