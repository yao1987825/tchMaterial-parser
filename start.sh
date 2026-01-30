#!/bin/bash

echo "======================================"
echo "  国家中小学智慧教育平台 资源下载工具"
echo "  Docker 快速启动脚本"
echo "======================================"
echo

# 检查Docker是否运行
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker未运行，请先启动Docker"
    exit 1
fi

# 检查DISPLAY环境变量
if [ -z "$DISPLAY" ]; then
    echo "❌ DISPLAY环境变量未设置"
    echo "请确保您在桌面环境中运行此脚本"
    exit 1
fi

echo "✅ Docker运行正常"
echo "✅ DISPLAY: $DISPLAY"
echo

# 授予X11权限
echo "🔓 授予X11权限..."
xhost +local:docker > /dev/null 2>&1

# 创建必要的目录
mkdir -p downloads data
echo "✅ 已创建目录: downloads/ data/"
echo

# 启动容器
echo "🚀 启动容器..."
docker-compose up -d

if [ $? -eq 0 ]; then
    echo
    echo "======================================"
    echo "✅ 启动成功！"
    echo "======================================"
    echo
    echo "📖 使用说明："
    echo "  - GUI界面应该已在您的屏幕上显示"
    echo "  - 下载的PDF文件将保存在 ./downloads/ 目录"
    echo "  - Access Token将保存在 ./data/ 目录"
    echo
    echo "🔧 常用命令："
    echo "  - 查看日志: docker-compose logs -f"
    echo "  - 停止容器: docker-compose down"
    echo "  - 重启容器: docker-compose restart"
    echo
    echo "📝 停止容器后，运行以下命令清理X11权限:"
    echo "  xhost -local:docker"
    echo
else
    echo
    echo "❌ 启动失败，请查看错误信息"
    exit 1
fi
