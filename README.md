# 智能体项目集合

这是一个包含多个智能体应用的项目集合，涵盖计算器、倒计时、菜单管理等功能。

## 📁 项目结构

```
├── calculator_agent.py      # 计算器智能体
├── agent_model.py           # 智能体核心模型
├── countdown_agent.py       # 考试倒计时智能体
├── simple_calculator_agent.py # 简易计算器智能体
├── canteen_menu_agent.py    # 食堂菜单智能体
├── calculator.html          # 计算器网页
├── countdown.html           # 倒计时网页
├── canteen_menu.html        # 食堂菜单网页
└── README.md                # 项目说明
```

## 🤖 智能体列表

### 1. 计算器智能体 (`calculator_agent.py`)
- 支持基本数学运算：+、-、*、/
- 支持高级运算：幂运算(^)、根号(√)、百分比(%)
- 支持数学常量：π、e
- 支持三角函数和对数函数

### 2. 智能体核心模型 (`agent_model.py`)
- 工具调用系统
- 记忆系统（对话历史、知识库）
- 状态管理
- 意图分析

### 3. 考试倒计时智能体 (`countdown_agent.py`)
- **A分支**：页面样式背景美化（动态粒子背景、毛玻璃效果）
- **B分支**：倒计时计时逻辑（开始、暂停、恢复、重置）
- 毫秒级精度显示
- 进度条显示

### 4. 简易计算器智能体 (`simple_calculator_agent.py`)
- **A分支**：按钮布局外观美化（深色主题、悬停动画）
- **B分支**：加减乘除计算逻辑
- 键盘支持
- 错误处理

### 5. 食堂菜单智能体 (`canteen_menu_agent.py`)
- **A分支**：菜单骨架布局（卡片式展示、响应式设计）
- **B分支**：分类筛选功能（8种分类切换）
- 16道默认菜品数据
- 添加新菜品功能

## 🚀 快速开始

```bash
# 运行计算器智能体
python calculator_agent.py

# 运行考试倒计时智能体
python countdown_agent.py

# 运行简易计算器智能体
python simple_calculator_agent.py

# 运行食堂菜单智能体
python canteen_menu_agent.py
```

## 📋 生成的网页文件

每个智能体都可以生成对应的HTML页面：
- `calculator.html` - 交互式计算器网页
- `countdown.html` - 考试倒计时网页
- `canteen_menu.html` - 食堂菜单网页

直接在浏览器中打开即可使用。

## 🛠️ 技术栈

- Python 3.x
- HTML5 + CSS3 + JavaScript
- 响应式设计
- 动态CSS动画

## 📝 License

MIT License
