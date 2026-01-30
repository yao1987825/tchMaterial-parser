#!/bin/bash

echo "======================================"
echo "  停止并清理容器"
echo "======================================"
echo

# 停止容器
echo "🛑 停止容器..."
docker-compose down

if [ $? -eq 0 ]; then
    echo "✅ 容器已停止"
else
    echo "⚠️  停止时出现警告"
fi

echo

# 清理X11权限
echo "🔒 清理X11权限..."
xhost -local:docker > /dev/null 2>&1

echo "✅ 清理完成"
echo
