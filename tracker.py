#!/usr/bin/env python3
"""
Docker镜像Pull Count追踪器
定期获取Docker Hub镜像的pull count并保存到CSV文件
"""

import requests
import csv
import time
import schedule
import os
from datetime import datetime

# 检查并自动创建配置文件
if not os.path.exists('config.py'):
    print("未找到配置文件，正在创建 config.py...")
    config_content = '''"""
配置文件
可以在这里修改要追踪的镜像仓库和执行频率
"""

# 要追踪的Docker镜像仓库列表
DOCKER_REPOS = [
    "coolfan1024/xiaomi-album-syncer",
    # 可以添加更多镜像仓库，例如：
    # "nginx",
    # "redis", 
    # "mysql",
]

# 执行频率配置
SCHEDULE_CONFIG = {
    "type": "hourly",  # 可选: "hourly", "daily", "minutes"
    "value": 1,        # 如果type是minutes，这里表示多少分钟；如果是daily，可以设置具体时间如"10:30"
}'''
    
    with open('config.py', 'w', encoding='utf-8') as f:
        f.write(config_content)
    print("配置文件已创建，请根据需要修改 config.py")

from config import DOCKER_REPOS, SCHEDULE_CONFIG


class DockerPullTracker:
    def __init__(self, repos=None):
        self.repos = repos or DOCKER_REPOS
        self.csv_file = "docker_pull_count.csv"
        self.setup_csv()
    
    def setup_csv(self):
        """初始化CSV文件，如果不存在则创建并添加表头"""
        if not os.path.exists(self.csv_file):
            with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['timestamp', 'pull_count', 'image_repo'])
    
    def get_pull_count(self, repo):
        """获取指定仓库的pull count"""
        api_url = f"https://hub.docker.com/v2/repositories/{repo}"
        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            data = response.json()
            return data.get('pull_count', 0)
        except requests.RequestException as e:
            print(f"获取 {repo} pull count失败: {e}")
            return None
    
    def save_to_csv(self, repo, pull_count):
        """保存数据到CSV文件"""
        timestamp = int(time.time())
        
        with open(self.csv_file, 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, pull_count, repo])
        
        # 显示时间用于日志
        readable_time = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{readable_time}] 已保存 {repo} 的pull count: {pull_count:,}")
    
    def track_all_repos(self):
        """获取并保存所有仓库的pull count"""
        print(f"\n开始追踪 {len(self.repos)} 个镜像仓库...")
        for repo in self.repos:
            pull_count = self.get_pull_count(repo)
            if pull_count is not None:
                self.save_to_csv(repo, pull_count)
            time.sleep(1)  # 避免API请求过于频繁


def setup_schedule(tracker):
    """根据配置设置执行计划"""
    schedule_type = SCHEDULE_CONFIG.get("type", "hourly")
    value = SCHEDULE_CONFIG.get("value", 1)
    
    if schedule_type == "hourly":
        schedule.every().hour.do(tracker.track_all_repos)
        print(f"已设置每小时执行一次")
    elif schedule_type == "minutes":
        schedule.every(value).minutes.do(tracker.track_all_repos)
        print(f"已设置每{value}分钟执行一次")
    elif schedule_type == "daily":
        if isinstance(value, str):
            schedule.every().day.at(value).do(tracker.track_all_repos)
            print(f"已设置每天{value}执行一次")
        else:
            schedule.every().day.do(tracker.track_all_repos)
            print(f"已设置每天执行一次")


def main():
    tracker = DockerPullTracker()
    
    # 立即执行一次
    print("正在初始化，获取当前所有镜像的pull count...")
    tracker.track_all_repos()
    
    # 设置定时任务
    setup_schedule(tracker)
    
    print("\nDocker pull count追踪器已启动...")
    print("按 Ctrl+C 停止程序")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n程序已停止")


if __name__ == "__main__":
    main()