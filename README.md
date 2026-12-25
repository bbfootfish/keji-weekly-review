# 科技装备部周报审核 Skill（keji-zhuangbei-weekly-review）

审核《科技装备部周例会工作汇报材料》，默认只审 **"6.【机车智慧检修体系】"** 章节：
以上周科技部周报为基线，逐条核对本周是否真正完成；并与机务公司《智慧检修项目工作周报》
交叉核对内容是否已写入。输出 **完成 / 延期 / 漏项 / 需核实** 结论，以及可直接复制给
其他单位执行的整改清单。

## 目录结构

```
keji-zhuangbei-weekly-review/
├── SKILL.md                      # 主文件：流程、判定规则、输出格式
├── scripts/
│   └── dump_docx.py              # docx 结构化解析脚本（无需 python-docx）
└── references/
    └── review-method.md          # 解析细节、延期判定案例、交叉核对要点
```

## 安装方式

1. 解压本压缩包，得到 `keji-zhuangbei-weekly-review/` 目录。
2. 将整个目录放入技能目录（与本机已有 skill 同级），例如：

   ```
   ~/.dsh/skills/keji-zhuangbei-weekly-review/
   ```

   （也可放入你自己的 Agent 技能根目录，保持目录名不变即可。）

3. 重启会话 / 重新加载技能列表，让新 skill 被识别。
4. 使用时直接说明任务，或输入 `/keji-zhuangbei-weekly-review`，并提供**本期科技部周报**、
   **上周科技部周报**、**机务公司智慧检修周报**三份 `.docx` 的路径。

## 与 jiwu-weekly-report 的区别

| | jiwu-weekly-report | keji-zhuangbei-weekly-review |
|---|---|---|
| 审核对象 | 机务（智慧检修项目）工作周报 | 科技装备部周例会工作汇报材料 |
| 章节范围 | 全部课题 | 默认仅"6.【机车智慧检修体系】" |
| 基线 | 上期机务周报的"下周工作计划" | 上周科技部周报第 6 章的"本周计划" |
| 交叉核对 | 无 | 机务周报 → 科技部周报第 6 章写入情况 |
| 输出 | 完成 / 延期 / 漏项 | 完成 / 延期 / 漏项 / 需核实 + 可复制执行清单 |
