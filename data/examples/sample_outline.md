---
title: "AI 提效实战"
author: "张真真"
date: "2026年4月"
theme: memphis
---

## Slide 1: 封面
> layout: cover
> subtitle: 从自动化执行到价值思考
> accent: hot_pink
以及为什么每个人都需要一个"第二大脑"

## Slide 2: 我的 AI 使用全景
> layout: content
> section_tag: AI 实战案例
> accent: electric_blue

> quote: 我把所有重复第三次的事都交给了 AI。不是让 AI 替代我思考，而是让 AI 做"手"的活，我把时间留给"脑"。

## Slide 3: 案例 — 科技项目申报书
> layout: case_study
> section_tag: 案例一
> subtitle: 北京市科委 2026 年科技服务业项目 | 风/光/变电故障诊断智能体
> accent: hot_pink

### 痛点
- 申报书格式固定、内容重复度高
- 每次换项目都要重新组织技术路线、创新点
- 从零组织 3 大研究任务

### 做法
1. 把历年申报书模板整理成结构化 prompt
2. 输入项目名称 + 核心技术点 + 目标指标
3. AI 生成完整初稿，人做行业术语校验

### 关键认知
"人提供行业知识骨架，AI 填充内容血肉。"

### 数据
- 故障覆盖率: ≥ 85%
- 采纳率: ≥ 70%
- 发明专利: 1 项

## Slide 4: 案例 — 软件著作权
> layout: case_study
> section_tag: 案例二
> subtitle: 面向风电/光伏/储能场站的智能化运营助手
> accent: electric_blue

### 痛点
- 60 页源代码 + 功能说明书
- 27+ 个功能点逐个配截图
- 格式严格，整理过程机械但耗时 1 周

### 做法
1. AI 自动提取系统功能清单
2. Python 脚本批量截图 + 自动排版
3. 5 大模块：图片导入、故障诊断、仪表识别、安全检查、动态推荐

### 关键认知
"当一件事你已经做了第二次，就该写脚本让它永远不用人手做了。"

### 数据
- 准确率: ≥ 95%
- 响应提速: 60-100x
- 年节约成本: 300万+

## Slide 5: 案例 — 公众号自动化
> layout: content
> section_tag: 案例三
> accent: sunset_orange

### 完整自动化流水线
1. AI 写作
2. PIL 生成封面（900x500 深色渐变）
3. 自定义 MD→HTML 转换器
4. API 推送草稿箱
5. Playwright 浏览器自动化数据采集

### 技术栈
- push_claude_8articles.py — 批量发布 Claude 系列
- gen_covers.py — 自动生成主题配色封面图
- wechat_analytics.py — Playwright 浏览器自动化截图

> quote: "AI 不只是帮你'做'一件事，它能帮你把一整条工作流串起来。"

## Slide 6: 案例 — 产品 Demo
> layout: content
> section_tag: 案例四
> subtitle: AI 助手"能力发现"功能
> accent: purple

### 数据
- 系统能力: 27+
- 平均使用: 3.2
- 功能闲置: 80%
- 新员工上手: 10-14天

### 做法
1. 用自然语言描述推荐问题的交互场景和引导逻辑
2. AI 直接生成可运行的 HTML 推荐页面 Demo
3. 微调样式，10 分钟内出可演示原型

> quote: "AI 把'能不能做'变成了'想不想做'。产品经理自己 10 分钟出 Demo。"

## Slide 7: 一个灵魂问题
> layout: transition
> subtitle: 你省下来的时间，用来干什么？

## Slide 8: 两种时间分配模式
> layout: content
> section_tag: 思考
> accent: electric_blue

### 模式 A
- 原来：做 3 件事，每件 1 小时
- 现在：AI 帮 3 件事，省 3 小时
- 结果：做 6 件？做 9 件？
- 这只是用 AI 加速内卷

### 模式 B
- 原来：做 3 件事，没有时间总结
- 现在：AI 帮 3 件事，省 3 小时
- 结果：2h 深度思考 + 1h 知识沉淀
- 用 AI 提升认知天花板

> quote: "AI 应该让你变得更聪明，而不是更忙。" — Mo Gawdat（前 Google X）

## Slide 9: 真正有价值的事情
> layout: section
> section_tag: 价值定位
> accent: electric_blue

### 三件事
- 行业判断力 — 这个技术方向对不对？客户真正要的是什么？
- 跨领域联想 — Agent 架构能用于风电运维？其他行业的做法搬到新能源？
- 知识沉淀 — 每次踩的坑记下来了吗？一年后的你能找回今天的思考吗？

> quote: 这三件事有一个共同前提：你需要一个能长期积累、随时调用的知识系统。

## Slide 10: 为什么需要个人知识库
> layout: content
> section_tag: 知识库
> accent: electric_blue

### 三个阶段
- 没有 AI：信息散落各处，学过的东西过几个月就忘了
- 有 AI 没知识库：AI 能做事但不知道你的行业，每次重新喂背景
- AI + 知识库：知识库=长期记忆，AI=即时执行力

> quote: 核心区别：wiki 是持久化、复合增长的产物——交叉引用已建好，矛盾已标记。

## Slide 11: Karpathy 三层架构
> layout: content
> section_tag: 知识库
> accent: purple

### 三层结构
1. raw/ — 原始资料，不可变，LLM 只读
2. wiki/ — 结构化知识，LLM 拥有并维护
3. CLAUDE.md — Schema 配置，告诉 LLM 怎么维护

> quote: "Obsidian 是 IDE，LLM 是程序员，wiki 是代码库。" — Karpathy

## Slide 12: 推荐工具
> layout: content
> section_tag: 知识库
> accent: electric_blue

### 为什么选 Obsidian
- 本地文件：你的知识永远在你手里
- Markdown：纯文本，任何编辑器能打开
- 双向链接：知识点互相引用，形成网状结构

### LLM 做什么
- Ingest：丢资料 → 生成 10-15 个 wiki 页面
- Query：提问 → 查 index → 综合回答
- Lint：健康检查 → 找矛盾/孤立页

## Slide 13: 实际操作
> layout: content
> section_tag: 知识库
> accent: electric_blue

### 三步搭建
1. 安装 Obsidian → 新建仓库 → 建 raw/ + wiki/ 目录 → 配置 CLAUDE.md
2. Ingest（录入）：资料丢进 raw/ → LLM 写来源摘要 + 概念定义 → 更新 index + log
3. Query + Lint：提问题查 index 综合回答 / 定期健康检查找矛盾和孤立页

> quote: 不需要一次建好，先从"扔东西"开始，慢慢就会长出结构。

## Slide 14: 真实例子
> layout: content
> section_tag: 知识库
> accent: electric_blue

### 我的知识库
- 28 个 wiki 页面
- 11 份来源
- 3 个领域

### 场景
- 录入：一篇 Agent Harness 英文长文 → 一次生成 10 个新页面
- 查询：我问"未来软件设计变革怎么思考？" → 综合引用 3 篇文章回答
- 沉淀效果：一个月前录入的电力交易知识 → 今天直接调取

## Slide 15: 三个行动
> layout: section
> section_tag: 行动
> accent: hot_pink

### 行动
- 今天 — 找一件重复的事，让 AI 帮你做
- 本周 — 建一个 Obsidian 仓库，丢第一篇文章进去
- 持续 — 每周加一条，不需要完美

> quote: 一年 52 条，两年就是竞争壁垒！

## Slide 16: 总结
> layout: summary
> subtitle: 而思考的成果，需要一个地方存放——那就是你的个人知识库。
> accent: hot_pink

### 逻辑链
- 四个案例 → 同一个套路：找标杆 → 人做判断 → AI 执行 → 沉淀方法论
- 一个问题 → 人的价值在哪里
- 一个答案 → 个人知识库（Karpathy 模式）

### 起步路径
- 今天: 用 AI 自动化一件小事
- 本周: 建 Obsidian + 第一个 wiki 页面
- 本月: 形成自己的录入-查询习惯

## Slide 17: Q&A
> layout: qna
> subtitle: 感谢聆听！ | 张真真
> accent: electric_blue

### References
- Karpathy — A pattern for building personal knowledge bases using LLMs
- Box CEO 谈 Agent 时代企业软件设计（a16z Podcast）
- Mo Gawdat 谈 AI 下一阶段个人定位（Silicon Valley Girl）
