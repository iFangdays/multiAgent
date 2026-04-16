
# 多Agent个人助手

基于 LangChain + LangGraph 的多Agent全能个人助手。

## 功能

- **编程工程师**: 编写和调试代码
- **测试工程师**: 为代码编写测试用例
- **UI设计师**: 设计用户界面
- **前端工程师面试官**: 进行前端技术面试
- **数据分析师**: 分析数据和创建可视化
- **理财投资经理**: 提供投资建议

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

复制 `.env.example` 为 `.env` 并填入你的 API keys:

```bash
cp .env.example .env
# 编辑 .env 文件
```

### 运行

命令行界面:
```bash
python main.py
```

Streamlit 网页界面:
```bash
streamlit run ui/streamlit_app.py
```

## 项目结构

```
multi-agent-personal-assistant/
├── config/          # 配置
├── agents/          # Agent实现
├── tools/           # 工具集
├── coordination/    # 多Agent协调
├── memory/          # 记忆管理
├── ui/              # 用户界面
└── tests/           # 测试
```
