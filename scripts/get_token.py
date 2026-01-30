#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
国家中小学智慧教育平台 - Access Token 自动获取工具
使用Selenium自动化浏览器提取Token
"""

import sys
import json
import time
import os
import argparse
from pathlib import Path

# 导入Selenium相关模块
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from webdriver_manager.chrome import ChromeDriverManager
    from webdriver_manager.firefox import GeckoDriverManager
    from selenium.webdriver.chrome.service import Service as ChromeService
    from selenium.webdriver.firefox.service import Service as FirefoxService
except ImportError:
    print("❌ 缺少Selenium依赖")
    print("   请运行: pip install -r scripts/requirements-selenium.txt")
    sys.exit(1)

# 配置常量
LOGIN_URL = "https://auth.smartedu.cn/uias/login"
SUCCESS_URL_PATTERN = "smartedu.cn"
TIMEOUT_SECONDS = 300  # 5分钟登录超时

# 配置文件路径
PROJECT_ROOT = Path(__file__).parent.parent
# Docker环境: 保存到项目的data目录（会被挂载到容器）
DOCKER_CONFIG = PROJECT_ROOT / "data" / "data.json"
# 本地环境: 保存到用户主目录的.config目录
LOCAL_CONFIG = Path.home() / ".config" / "tchMaterial-parser" / "data.json"


def get_browser_driver(browser_type='chrome', headless=False):
    """获取浏览器驱动"""
    if browser_type == 'chrome':
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # 添加用户数据目录（可选，保持登录状态）
        user_data_dir = Path("/tmp/chrome-selenium")
        user_data_dir.mkdir(exist_ok=True)
        options.add_argument(f'--user-data-dir={user_data_dir}')
        
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )
    elif browser_type == 'firefox':
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument('--headless')
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )
    else:
        raise ValueError(f"不支持的浏览器: {browser_type}")
    
    return driver


def wait_for_login(driver, timeout=TIMEOUT_SECONDS):
    """等待用户登录"""
    print("⏳ 等待登录...")
    print(f"   请在浏览器中完成登录操作（{timeout//60}分钟内）")
    print("   登录成功后脚本会自动提取Token\n")
    
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: SUCCESS_URL_PATTERN in d.current_url and "login" not in d.current_url
        )
        print("✅ 检测到登录成功！")
        return True
    except Exception as e:
        print(f"❌ 等待登录超时: {e}")
        return False


def extract_token(driver):
    """从localStorage提取Access Token"""
    try:
        # 执行JavaScript获取所有localStorage键
        keys = driver.execute_script("return Object.keys(localStorage);")
        
        # 查找ND_UC_AUTH开头的键
        auth_key = None
        for key in keys:
            if key.startswith("ND_UC_AUTH"):
                auth_key = key
                break
        
        if not auth_key:
            print("❌ 未找到ND_UC_AUTH，请确保已登录")
            print(f"   localStorage中的键: {keys}")
            return None
        
        # 获取并解析token数据
        token_data_str = driver.execute_script(f"return localStorage.getItem('{auth_key}');")
        if not token_data_str:
            print("❌ Token数据为空")
            return None
        
        token_data = json.loads(token_data_str)
        access_token = json.loads(token_data['value'])['access_token']
        
        return access_token
        
    except Exception as e:
        print(f"❌ 提取Token失败: {e}")
        return None


def save_token(token, config_path):
    """保存Token到配置文件"""
    try:
        config_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 读取现有配置
        config = {}
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
        
        # 更新Token
        config['AccessToken'] = token
        
        # 保存配置
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Token已保存到: {config_path}")
        return True
        
    except Exception as e:
        print(f"❌ 保存Token失败: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description='自动获取Access Token（使用虚拟环境）',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 使用Chrome浏览器，保存到Docker配置
  python get_token.py --docker
  
  # 使用Firefox浏览器
  python get_token.py --browser firefox
  
  # 仅显示Token，不保存
  python get_token.py --no-save
  
  # 自定义保存路径
  python get_token.py --output /path/to/token.txt
        """
    )
    
    parser.add_argument('--browser', '-b', 
                       choices=['chrome', 'firefox'], 
                       default='chrome', 
                       help='选择浏览器类型（默认: chrome）')
    parser.add_argument('--docker', '-d', 
                       action='store_true', 
                       help='保存到Docker配置目录（./data/data.json）')
    parser.add_argument('--output', '-o', 
                       help='直接输出到文件而非配置文件')
    parser.add_argument('--no-save', '-n',
                       action='store_true',
                       help='仅显示Token，不保存到文件')
    parser.add_argument('--timeout', '-t',
                       type=int,
                       default=TIMEOUT_SECONDS,
                       help='登录超时时间（秒，默认: 300）')
    parser.add_argument('--headless',
                       action='store_true',
                       help='无头模式运行（不显示浏览器窗口）')
    
    args = parser.parse_args()
    
    # 确定保存路径
    if args.output:
        config_path = Path(args.output)
    elif args.docker:
        config_path = DOCKER_CONFIG
    else:
        config_path = LOCAL_CONFIG
    
    # 检查虚拟环境
    if 'VIRTUAL_ENV' not in os.environ:
        print("⚠️  警告: 未检测到虚拟环境")
        print("   建议先运行: source venv/bin/activate")
        print("   或使用: ./get-token.sh")
        print()
        time.sleep(2)
    
    print("=" * 70)
    print("  国家中小学智慧教育平台 - Access Token 自动获取工具")
    print("  (使用虚拟环境)")
    print("=" * 70)
    print()
    
    # 创建浏览器驱动
    print(f"🌐 启动 {args.browser.capitalize()} 浏览器...")
    if args.headless:
        print("   ⚙️  无头模式")
    
    driver = get_browser_driver(args.browser, args.headless)
    
    try:
        # 导航到登录页面
        print(f"🔗 打开登录页面: {LOGIN_URL}")
        driver.get(LOGIN_URL)
        
        # 等待用户登录
        if not wait_for_login(driver, args.timeout):
            print("❌ 登录超时，请重试")
            return 1
        
        time.sleep(2)  # 等待页面加载
        
        # 提取Token
        print("🔑 提取Access Token...")
        token = extract_token(driver)
        
        if not token:
            print("❌ Token提取失败")
            return 1
        
        print(f"✅ 成功获取Token: {token[:20]}...{token[-10:]}")
        
        # 保存Token
        if args.no_save:
            print("\n📋 完整Token:")
            print(token)
        else:
            if save_token(token, config_path):
                print()
                print("=" * 70)
                print("✅ Token已保存，可以正常使用下载工具了！")
                print("=" * 70)
                print()
                print("📝 下一步:")
                if args.docker:
                    print("   1. 重启Docker容器加载新Token:")
                    print("      docker-compose restart")
                else:
                    print("   1. 直接运行下载工具，Token会自动加载")
        
        return 0
        
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断")
        return 130
        
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        return 1
        
    finally:
        # 关闭浏览器
        print("\n🔄 关闭浏览器...")
        driver.quit()
        print("👋 完成！")


if __name__ == "__main__":
    sys.exit(main())
