# ⏰ Access Token 有效期管理

## 📋 目录
- [Token有效期说明](#token有效期说明)
- [Token过期检测](#token过期检测)
- [Token更新方法](#token更新方法)
- [自动化更新](#自动化更新)
- [最佳实践](#最佳实践)

---

## Token有效期说明

### 有效期时长

Access Token的有效期通常为 **7天**

### Token过期症状

当Token过期时，会出现以下情况：

```bash
❌ 下载失败
❌ 提示"Access Token无效"
❌ 提示"认证失败"
```

### Token过期原因

1. **时间过期**: 超过7天未使用
2. **账号登出**: 在浏览器中主动登出
3. **密码修改**: 修改密码后Token失效
4. **安全策略**: 平台强制更新Token

---

## Token过期检测

### 方法1: 检查文件修改时间

```bash
# 查看Token文件最后修改时间
ls -l ~/.config/tchMaterial-parser/data.json

# 或Docker环境
ls -l data/data.json
```

### 方法2: 手动测试

运行下载工具，观察是否提示Token无效。

### 方法3: 自动检测脚本

创建 `check-token.sh`:

```bash
#!/bin/bash
# 检查Token是否过期

TOKEN_FILE="$HOME/.config/tchMaterial-parser/data.json"

# Docker环境
if [ -f "data/data.json" ]; then
    TOKEN_FILE="data/data.json"
fi

if [ ! -f "$TOKEN_FILE" ]; then
    echo "❌ Token文件不存在"
    exit 1
fi

# 获取文件修改时间（秒）
TOKEN_AGE=$(( $(date +%s) - $(stat -c %Y "$TOKEN_FILE") ))

# 计算天数
TOKEN_DAYS=$(( TOKEN_AGE / 86400 ))

echo "📝 Token文件: $TOKEN_FILE"
echo "⏰ 已使用: $TOKEN_DAYS 天"

if [ $TOKEN_DAYS -ge 7 ]; then
    echo "❌ Token可能已过期（超过7天）"
    echo "   建议重新获取:"
    echo "   ./get-token.sh"
    exit 1
else
    echo "✅ Token可能仍然有效"
    exit 0
fi
```

---

## Token更新方法

### 方法1: 手动更新（推荐）

```bash
# 1. 获取新Token
./get-token.sh --docker

# 2. 重启容器
docker-compose restart

# 3. 验证
docker-compose logs
```

### 方法2: 本地环境更新

```bash
# 不加 --docker 参数
./get-token.sh
```

### 方法3: 手动输入Token

1. 在浏览器中手动获取Token
2. 在程序界面点击"设置Token"
3. 粘贴Token并保存

---

## 自动化更新

### 方法1: 使用Cron定时更新

```bash
# 编辑crontab
crontab -e

# 每周日凌晨3点更新Token
0 3 * * 0 cd /path/to/tchMaterial-parser && ./get-token.sh --docker && docker-compose restart
```

### 方法2: 使用Systemd定时器（推荐）

创建 `tchmaterial-token-refresh.service`:

```ini
[Unit]
Description=Refresh Access Token for tchMaterial-parser

[Service]
Type=oneshot
WorkingDirectory=/home/yao/开发项目/tchMaterial-parser
ExecStart=/home/yao/开发项目/tchMaterial-parser/get-token.sh --docker
ExecStartPost=/usr/bin/docker-compose restart
User=yao
```

创建 `tchmaterial-token-refresh.timer`:

```ini
[Unit]
Description=Timer for refreshing Access Token

[Timer]
OnCalendar=weekly
Persistent=true

[Install]
WantedBy=timers.target
```

启用定时器:

```bash
# 复制配置文件
sudo cp tchmaterial-token-refresh.* /etc/systemd/system/

# 重新加载systemd
sudo systemctl daemon-reload

# 启用定时器
sudo systemctl enable tchmaterial-token-refresh.timer

# 启动定时器
sudo systemctl start tchmaterial-token-refresh.timer

# 查看状态
sudo systemctl status tchmaterial-token-refresh.timer
```

### 方法3: 自动检测并更新

创建 `auto-refresh.sh`:

```bash
#!/bin/bash
# 自动检测Token是否过期，如果过期则更新

# 运行检测脚本
./check-token.sh

# 如果检测失败（Token过期）
if [ $? -ne 0 ]; then
    echo "🔄 Token已过期，自动更新..."
    ./get-token.sh --docker
    docker-compose restart
    echo "✅ Token已更新并重启容器"
else
    echo "✅ Token仍然有效，无需更新"
fi
```

---

## 最佳实践

### 1. 定期更新策略

**推荐周期**: 每周更新一次

```bash
# 每周一更新
0 0 * * 1 cd /path/to/tchMaterial-parser && ./get-token.sh --docker && docker-compose restart
```

### 2. 主动更新

在下载重要资源前，主动更新Token：

```bash
# 下载前更新
./get-token.sh --docker
docker-compose restart

# 等待容器启动
sleep 5

# 开始下载
```

### 3. 备份Token

```bash
# 备份当前Token
cp data/data.json "data/token_backup_$(date +%Y%m%d).json"
```

### 4. 监控Token状态

创建日志记录Token更新：

```bash
#!/bin/bash
# 记录Token更新到日志

LOG_FILE="token_update.log"
DATE=$(date '+%Y-%m-%d %H:%M:%S')

echo "[$DATE] 开始更新Token..." >> $LOG_FILE

./get-token.sh --docker >> $LOG_FILE 2>&1

if [ $? -eq 0 ]; then
    echo "[$DATE] Token更新成功" >> $LOG_FILE
    docker-compose restart
    echo "[$DATE] 容器已重启" >> $LOG_FILE
else
    echo "[$DATE] Token更新失败" >> $LOG_FILE
fi
```

---

## Token有效期计算

### 计算Token使用天数

```bash
# 本地环境
TOKEN_FILE="$HOME/.config/tchMaterial-parser/data.json"

# Docker环境
if [ -f "data/data.json" ]; then
    TOKEN_FILE="data/data.json"
fi

# 计算天数
if [ -f "$TOKEN_FILE" ]; then
    TOKEN_AGE=$(( $(date +%s) - $(stat -c %Y "$TOKEN_FILE") ))
    TOKEN_DAYS=$(( TOKEN_AGE / 86400 ))
    TOKEN_HOURS=$(( (TOKEN_AGE % 86400) / 3600 ))
    
    echo "Token已使用: $TOKEN_DAYS 天 $TOKEN_HOURS 小时"
else
    echo "Token文件不存在"
fi
```

### 剩余天数估算

```bash
# 假设Token有效期为7天
REMAINING_DAYS=$(( 7 - TOKEN_DAYS ))

if [ $REMAINING_DAYS -gt 0 ]; then
    echo "Token预计还有 $REMAINING_DAYS 天过期"
else
    echo "⚠️ Token可能已过期"
fi
```

---

## 故障排查

### 问题1: Token已过期但仍能下载

**原因**: 程序使用了未登录的下载方法

**解决**: 仍然建议更新Token以获得更可靠的下载：

```bash
./get-token.sh --docker
docker-compose restart
```

### 问题2: Token更新后仍然失败

**检查**:
```bash
# 检查新Token是否正确保存
cat data/data.json

# 检查容器内是否正确加载
docker exec tchmaterial-parser cat /home/app/.config/tchMaterial-parser/data.json
```

### 问题3: 自动更新失败

**检查**:
```bash
# 检查cron任务
crontab -l

# 检查systemd定时器
sudo systemctl status tchmaterial-token-refresh.timer

# 查看日志
tail -f /var/log/syslog | grep tchmaterial
```

---

## 总结

| 项目 | 说明 |
|------|------|
| **有效期** | 通常7天 |
| **过期症状** | 下载失败、认证失败 |
| **更新方法** | 运行 `./get-token.sh --docker` |
| **重启容器** | `docker-compose restart` |
| **推荐更新频率** | 每周一次 |
| **自动化方式** | Cron或Systemd定时器 |

---

**记住Token的有效期，定期更新以保持最佳下载体验！** ⏰
