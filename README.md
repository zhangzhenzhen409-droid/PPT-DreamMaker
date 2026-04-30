# PPT DreamMaker

> 用 Markdown 大纲一键生成精美 PPT，支持孟菲斯、手绘涂鸦、Apple Keynote 三种风格。

**[在线试用 Demo](http://127.0.0.1:5000)** （本地启动后可用）

---

## 效果预览

| 孟菲斯风格 | 手绘涂鸦风格 | Apple Keynote 风格 |
|:---------:|:---------:|:---------:|
| <img src="docs/preview_memphis.png" width="280"> | <img src="docs/preview_handdrawn.png" width="280"> | <img src="docs/preview_apple_keynote.png" width="280"> |
| 高饱和撞色、几何装饰、活力青春 | 笔记本质感、胶带贴纸、马克笔涂鸦 | 深色主题、简洁排版、Apple 设计语言 |

---

## 功能特性

- **三种设计风格**：Memphis / Hand-drawn / Apple Keynote，风格鲜明、即开即用
- **Markdown 大纲驱动**：用你熟悉的 Markdown 写大纲，自动生成结构化 PPT
- **CLI + Web 双入口**：命令行党用 CLI，非技术用户用浏览器
- **逐字稿自动生成**：一键输出演讲备注 markdown，不遗漏任何一页
- **AI 大纲优化（可选）**：接入 Claude / GPT，一句话生成完整大纲结构
- **纯 Python 实现**：基于 python-pptx，生成的是原生可编辑 .pptx 文件

---

## 快速开始

### 安装

```bash
# 推荐使用 uv
pip install ppt-dreammaker

# 或使用 pip
pip install ppt-dreammaker
```

### 命令行生成

```bash
# 1. 查看内置模板
dreammaker templates list

# 2. 导出模板到文件，编辑你的内容
dreammaker templates show generic > my_outline.md

# 3. 生成 PPT
dreammaker generate -i my_outline.md --theme memphis -o output.pptx

# 4. 同时生成逐字稿
dreammaker generate -i my_outline.md --theme handdrawn -o output.pptx -n notes.md

# 5. 查看可用风格
dreammaker themes list

# 6. 生成风格预览（单页）
dreammaker themes preview apple_keynote -o preview.pptx
```

### Web 界面

```bash
# 安装 Web 依赖
pip install ppt-dreammaker[web]

# 启动服务
python -m ppt_dreammaker.web.app
```

打开 http://127.0.0.1:5000 即可使用。

---

## 大纲格式

用 Markdown 编写你的 PPT 大纲，支持 frontmatter 配置 + 多种页面布局：

```markdown
---
title: "我的演示文稿"
author: "张三"
date: "2026年4月"
theme: memphis
---

## Slide 1: 封面
> layout: cover
> subtitle: 你的副标题
> accent: hot_pink
作者信息

## Slide 2: 内容页
> layout: content
> section_tag: 第一部分
> accent: electric_blue

### 要点
- 要点一
- 要点二
- 要点三

## Slide 3: 案例研究
> layout: case_study
> section_tag: 案例一
> subtitle: 案例描述

### 痛点
- 问题一
- 问题二

### 做法
1. 第一步
2. 第二步

### 关键认知
"你的核心洞察"

### 数据
- 指标一: 85%
- 指标二: 2x
```

### 支持的布局类型

| 布局类型 | 说明 |
|---------|------|
| `cover` | 封面页 |
| `content` | 通用内容页 |
| `case_study` | 案例研究（痛点→做法→数据） |
| `table` | 表格展示页 |
| `summary` | 总结页 |
| `qna` | 问答页 |
| `transition` | 过渡/转折页 |
| `section` | 分区页（多列展示） |

### 可用强调色

| 色值名称 | 颜色 |
|---------|------|
| `hot_pink` | 玫红 |
| `electric_blue` | 电光蓝 |
| `sunset_orange` | 日落橙 |
| `purple` | 亮紫 |
| `red` | 正红 |
| `turquoise` | 松石绿 |
| `magenta` | 品红 |
| `yellow` | 金黄 |

---

## 三种风格

### Memphis（孟菲斯）

高饱和度撞色、几何装饰、活泼青春。适合：技术分享、创意提案、团队活动。

```bash
dreammaker generate -i outline.md --theme memphis -o memphis.pptx
```

### Hand-drawn（手绘涂鸦）

温暖的手绘质感，笔记本线条、胶带贴纸、马克笔涂鸦。适合：教育培训、轻松分享、个人笔记。

```bash
dreammaker generate -i outline.md --theme handdrawn -o handdrawn.pptx
```

### Apple Keynote

深色主题、简洁排版、Apple 设计语言。适合：正式汇报、商业提案、产品发布。

```bash
dreammaker generate -i outline.md --theme apple_keynote -o apple.pptx
```

---

## AI 大纲优化（可选）

需要配置 API Key 才能使用 AI 功能。

```bash
# 设置环境变量
export DREAMMAKER_AI_PROVIDER=anthropic
export DREAMMAKER_ANTHROPIC_API_KEY=sk-ant-...

# 或使用 OpenAI
export DREAMMAKER_AI_PROVIDER=openai
export DREAMMAKER_OPENAI_API_KEY=sk-...
```

> 无 API Key 时工具完全可用，AI 功能仅为锦上添花。

---

## 项目结构

```
ppt-dreammaker/
├── src/ppt_dreammaker/
│   ├── cli/                  # 命令行界面 (typer + rich)
│   ├── core/                 # 核心引擎 (数据模型 + 编排)
│   ├── themes/               # 风格插件 (memphis / handdrawn / apple_keynote)
│   ├── content/              # 大纲解析 + 模板
│   ├── ai/                   # AI 集成 (可选)
│   ├── utils/                # 公共工具函数
│   └── web/                  # Web 界面 (Flask)
├── data/
│   ├── examples/             # 示例大纲
│   └── outline_templates/    # 内置模板
└── tests/
```

---

## 开发

```bash
# 克隆项目
git clone https://github.com/your-username/ppt-dreammaker.git
cd ppt-dreammaker

# 使用 uv 安装开发依赖
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"

# 运行测试
dreammaker generate -i data/examples/sample_outline.md --theme memphis -o test.pptx
```

---

## 技术栈

| 组件 | 技术 |
|------|------|
| PPT 生成 | python-pptx |
| CLI | typer + rich |
| 数据模型 | pydantic |
| Web 后端 | Flask |
| AI 集成 | anthropic / openai SDK |

---

## 许可证

MIT License
