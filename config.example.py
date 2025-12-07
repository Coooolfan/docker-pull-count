"""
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
}