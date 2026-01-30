#!/bin/bash
# 检查Token状态和有效期

echo "======================================"
echo "  Access Token 状态检查"
echo "======================================"
echo

# 确定Token文件路径
TOKEN_FILE_LOCAL="$HOME/.config/tchMaterial-parser/data.json"
TOKEN_FILE_DOCKER="data/data.json"

# 检查本地Token
if [ -f "$TOKEN_FILE_LOCAL" ]; then
    echo "📝 本地Token:"
    echo "   文件: $TOKEN_FILE_LOCAL"
    
    # 获取文件修改时间
    LOCAL_AGE=$(( $(date +%s) - $(stat -c %Y "$TOKEN_FILE_LOCAL") ))
    LOCAL_DAYS=$(( LOCAL_AGE / 86400 ))
    LOCAL_HOURS=$(( (LOCAL_AGE % 86400) / 3600 ))
    
    echo "   已使用: ${LOCAL_DAYS}天 ${LOCAL_HOURS}小时"
    
    if [ $LOCAL_DAYS -ge 7 ]; then
        echo "   ⚠️  可能已过期（超过7天）"
    else
        REMAINING=$(( 7 - LOCAL_DAYS ))
        echo "   ✅ 仍有效（预计剩余 ${REMAINING}天）"
    fi
    echo
fi

# 检查Docker Token
if [ -f "$TOKEN_FILE_DOCKER" ]; then
    echo "🐳 Docker Token:"
    echo "   文件: $TOKEN_FILE_DOCKER"
    
    # 获取文件修改时间
    DOCKER_AGE=$(( $(date +%s) - $(stat -c %Y "$TOKEN_FILE_DOCKER") ))
    DOCKER_DAYS=$(( DOCKER_AGE / 86400 ))
    DOCKER_HOURS=$(( (DOCKER_AGE % 86400) / 3600 ))
    
    echo "   已使用: ${DOCKER_DAYS}天 ${DOCKER_HOURS}小时"
    
    if [ $DOCKER_DAYS -ge 7 ]; then
        echo "   ⚠️  可能已过期（超过7天）"
        echo
        echo "   🔄 建议更新:"
        echo "      ./get-token.sh --docker"
        echo "      docker-compose restart"
    else
        REMAINING=$(( 7 - DOCKER_DAYS ))
        echo "   ✅ 仍有效（预计剩余 ${REMAINING}天）"
    fi
    echo
fi

# 都不存在
if [ ! -f "$TOKEN_FILE_LOCAL" ] && [ ! -f "$TOKEN_FILE_DOCKER" ]; then
    echo "❌ 未找到Token文件"
    echo
    echo "   本地路径: $TOKEN_FILE_LOCAL"
    echo "   Docker路径: $TOKEN_FILE_DOCKER"
    echo
    echo "   📝 获取Token:"
    echo "      ./get-token.sh"
    echo
    exit 1
fi

echo "======================================"
