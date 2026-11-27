# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在此仓库中工作时提供指导。

## 项目概述

这是一个 AI/LLM 开发和 Python 编程的学习仓库。包含 AI 基础知识学习材料和计算器演示应用（Vue 3 + FastAPI 集成示例）。

## 仓库结构

```
langchain-Ai/
├── AI-基础/           # AI/LLM 学习资料
│   └── AI-基础.md     # 大模型部署、Langchain、提示词工程笔记
├── api/               # TypeScript API 服务模块
├── backend/           # Python FastAPI 后端服务
└── claudeCodeDemo.*   # 计算器演示（Vue组件 + 独立HTML文件）
```

## 计算器演示运行方式

### 后端服务 (FastAPI)
```bash
cd backend
pip install -r requirements.txt
python calculator_api.py
# 服务运行在 http://localhost:8000
```

### 前端
- `claudeCodeDemo.html` - 独立HTML文件，直接在浏览器中打开即可使用
- `claudeCodeDemo.vue` - Vue 3 组件，需要在 Vue 项目中引入使用

## AI基础知识要点

### 大模型部署方式
- **本地部署**: vLLM、SGLang、Transformers库 - 数据安全、自主可控，但初始成本高、需长期维护
- **官方开发API**: DeepSeek、Kimi、GLM 等 - 前期成本低、无需部署维护，但隐私不能保障
- **云服务平台**: 阿里百炼、火山引擎、百度千帆等 - 选择性高、前期成本低，但长期成本高、安全隐私难保障

### 提示词工程结构
编写优质提示词的核心要素：
1. **角色** - 给大模型设定角色与能力
2. **任务** - 明确核心请求，按步骤拆解复杂任务
3. **要求** - 指定风格与语气、明确输出格式、提供输入输出示例

## 相关项目

本仓库属于更大的工作空间 (`../python_test/`)：
- `python_base/` - Python 基础学习（数据容器、函数、面向对象、异常处理）
- `streamlit-AiChat/` - Streamlit AI 聊天应用