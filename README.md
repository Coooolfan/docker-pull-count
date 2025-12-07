# Docker Pull Count 追踪器

一个轻量级的Python项目，用于定期获取Docker Hub镜像的pull count并保存到CSV文件中。

## 功能特性

- 🐳 自动获取Docker Hub镜像的pull count
- 📊 数据保存为CSV格式，包含时间戳
- ⏰ 可配置的执行频率（每小时、每天、自定义分钟间隔）
- 📈 支持多个镜像仓库同时追踪
- 🛠️ 使用 uv 作为包管理器，快速安装依赖

## 安装依赖

项目使用 uv 作为包管理器：

```bash
# 安装 uv (如果尚未安装)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 同步依赖
uv sync
```

## 使用方法

```bash
uv run tracker.py
```

## 配置

首次运行时程序会自动创建 `config.py` 配置文件。你也可以参考 `config.example.py` 手动创建：

```python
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
    "type": "hourly",  # "hourly", "daily", "minutes"
    "value": 1,        # 分钟数或时间字符串如"10:30"
}
```

**注意**: `config.py` 文件已加入 `.gitignore`，不会被提交到版本控制中。

## 输出文件

所有镜像的数据保存到统一的CSV文件 `docker_pull_count.csv`：
- 包含字段: timestamp (数字时间戳), pull_count, image_repo
- 所有镜像的数据都在同一个文件中，便于统一管理和分析

## 项目结构

```
docker-pull-tracker/
├── pyproject.toml     # uv项目配置
├── uv.lock           # 依赖锁定文件  
├── config.example.py # 配置文件示例
├── tracker.py        # 主程序
├── .gitignore        # Git忽略文件
└── README.md         # 项目说明

# 运行时生成的文件 (已添加到 .gitignore)
├── config.py         # 实际配置文件
└── docker_pull_count.csv # 数据文件
```
